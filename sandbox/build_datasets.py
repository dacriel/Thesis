"""Draait EENMALIG tijdens `docker build` (zie dockerfile): haalt de standaard-benchmarks op en zet
ze als NumPy-arrays in /datasets, zodat geen enkel experiment ze nog moet downloaden.

Waarom (26 okt 2026): torchvision haalt CIFAR-10 van de server van de University of Toronto, die
vanaf deze verbinding 0,06-0,1 MB/s haalt -- 30 tot 45 minuten per download, en elke eindrun van
de agent moet zelfstandig zijn en downloadt dus opnieuw. Hugging Face levert dezelfde datasets aan
~5 MB/s. Vaste revisies (commit-hashes) zodat elke build exact dezelfde data bevat; de image-ID
staat in elk uitvoeringsrapport (reproduceerbaarheid).

Formaat per dataset: /datasets/<naam>.npz met x_train, y_train, x_test, y_test (uint8 / int64)
en classes (klassennamen). Afbeeldingen: CIFAR-10 (N, 32, 32, 3) RGB, (Fashion-)MNIST (N, 28, 28).
"""
import io
import json
import os
import urllib.request

import numpy as np
import pyarrow.parquet as pq
from PIL import Image

OUT = "/datasets"
DATASETS = {
    "cifar10": {
        "repo": "uoft-cs/cifar10", "revision": "0b2714987fa478483af9968de7c934580d0bb9a2", "dir": "plain_text",
        "classes": ["airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"],
        "sizes": (50000, 10000), "shape": (32, 32, 3),
    },
    "mnist": {
        "repo": "ylecun/mnist", "revision": "77f3279092a1c1579b2250db8eafed0ad422088c", "dir": "mnist",
        "classes": [str(i) for i in range(10)], "sizes": (60000, 10000), "shape": (28, 28),
    },
    "fashion_mnist": {
        "repo": "zalando-datasets/fashion_mnist", "revision": "531be5e2ccc9dba0c201ad3ae567a4f3d16ecdd2",
        "dir": "fashion_mnist",
        "classes": ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat", "Sandal", "Shirt", "Sneaker", "Bag",
                    "Ankle boot"],
        "sizes": (60000, 10000), "shape": (28, 28),
    },
}


def load_split(cfg: dict, split: str) -> tuple[np.ndarray, np.ndarray]:
    url = (f"https://huggingface.co/datasets/{cfg['repo']}/resolve/{cfg['revision']}/"
           f"{cfg['dir']}/{split}-00000-of-00001.parquet")
    data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "thesis-sandbox-build"}),
                                  timeout=120).read()
    table = pq.read_table(io.BytesIO(data)).to_pydict()
    img_col = next(k for k, v in table.items() if isinstance(v[0], dict) and "bytes" in v[0])
    x = np.stack([np.array(Image.open(io.BytesIO(d["bytes"]))) for d in table[img_col]]).astype(np.uint8)
    y = np.array(table["label"], dtype=np.int64)
    return x, y


os.makedirs(OUT, exist_ok=True)
summary = {}
for name, cfg in DATASETS.items():
    x_tr, y_tr = load_split(cfg, "train")
    x_te, y_te = load_split(cfg, "test")
    # Harde controles: een onvolledige of verkeerde dataset mag de image-build nooit halen.
    assert (len(x_tr), len(x_te)) == cfg["sizes"], (name, len(x_tr), len(x_te))
    assert x_tr.shape[1:] == cfg["shape"] and x_te.shape[1:] == cfg["shape"], (name, x_tr.shape)
    assert set(np.unique(y_tr)) == set(range(10)) and set(np.unique(y_te)) == set(range(10)), name
    np.savez(os.path.join(OUT, f"{name}.npz"), x_train=x_tr, y_train=y_tr, x_test=x_te, y_test=y_te,
             classes=np.array(cfg["classes"]))
    summary[name] = {"source": f"huggingface.co/datasets/{cfg['repo']}@{cfg['revision']}",
                     "train": len(x_tr), "test": len(x_te), "image_shape": list(cfg["shape"]),
                     "classes": cfg["classes"]}
    print(f"{name}: train {x_tr.shape}, test {x_te.shape}, OK", flush=True)

with open(os.path.join(OUT, "README.json"), "w") as f:
    json.dump(summary, f, indent=2)
