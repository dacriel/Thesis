# ---------------------------------------------------------
# Toegestane pip-packages voor de sandbox (25 september 2026).
# ---------------------------------------------------------
# Enige bron van waarheid voor "wat mag de sandbox zelf installeren" -- wordt
# ZOWEL gebruikt door de technische afdwinging in de container zelf
# (pip_guard.py, ENFORCEMENT, geen vertrouwen op prompt-instructies) ALS door
# de twee prompts die het model vertellen wat beschikbaar is
# (research_design/design_experiment.py, execution/execute_experiment.py) --
# zodat ontwerp en uitvoering nooit uit sync kunnen raken over wat er
# effectief gebouwd kan worden.
#
# Bewust een RUIME lijst (op vraag van de student: "zorg dat hij niks
# tekortkomt") i.p.v. een minimale — het punt van een allowlist is niet
# "zo weinig mogelijk", het is "een technische grens tegen een gehallucineerde
# of kwaadaardige packagenaam", terwijl elk redelijk ML/data-science/
# CS-onderzoeksexperiment gewoon kan vinden wat het nodig heeft.

ALLOWED_PACKAGES: set[str] = {
    # -- Deep learning --
    "torch", "torchvision", "torchaudio", "torchtext", "torchdata",
    "tensorflow", "tensorflow-cpu", "tf-keras", "keras",
    "jax", "jaxlib", "flax", "optax", "dm-haiku",
    "onnx", "onnxruntime", "onnxscript", "onnxconverter-common", "tf2onnx", "timm",
    "transformers", "datasets", "tokenizers", "accelerate", "diffusers",
    "sentence-transformers", "peft", "evaluate",
    "pytorch-lightning", "lightning", "fastai", "mxnet", "skorch",

    # -- Klassieke ML / boosting / AutoML / hyperparameter-tuning --
    "scikit-learn", "xgboost", "lightgbm", "catboost",
    "statsmodels", "imbalanced-learn", "hmmlearn",
    "scikit-optimize", "optuna", "hyperopt", "ray", "mlflow",
    "scikit-surprise",

    # -- NLP --
    "nltk", "spacy", "gensim", "textblob", "sentencepiece",
    "sacremoses", "regex", "ftfy", "langdetect", "rouge-score", "sacrebleu",

    # -- Computer vision --
    "opencv-python", "opencv-python-headless", "pillow", "scikit-image",
    "albumentations", "imageio", "kornia", "pycocotools",

    # -- Audio / spraak --
    "librosa", "soundfile", "pydub", "audioread", "webrtcvad",

    # -- Grafen / netwerken --
    "networkx", "igraph", "python-igraph", "dgl", "torch-geometric",
    "node2vec", "graph-tool",

    # -- Reinforcement learning / simulatie --
    "gymnasium", "gym", "stable-baselines3", "simpy", "pettingzoo",

    # -- Data-verwerking --
    "numpy", "pandas", "polars", "pyarrow", "dask", "vaex",
    "h5py", "tables", "xarray", "openpyxl", "xlrd", "xlsxwriter",
    "csvkit", "pyjanitor",

    # -- Wetenschappelijk rekenen --
    "scipy", "sympy", "numba", "cython", "numexpr",

    # -- Visualisatie --
    "matplotlib", "seaborn", "plotly", "bokeh", "altair",
    "graphviz", "pydot", "wordcloud",

    # -- Statistiek / Bayesiaans --
    "scikit-posthocs", "pingouin", "arviz", "pymc", "emcee", "lifelines",

    # -- Tijdreeksen --
    "statsforecast", "prophet", "tslearn", "pyts", "sktime",

    # -- Netwerken / security (relevant voor CS-onderwerpen buiten ML) --
    "scapy", "cryptography", "pycryptodome", "paramiko", "dnspython",

    # -- Databases / opslag --
    "sqlalchemy", "psycopg2-binary", "pymongo", "redis", "paho-mqtt",

    # -- Web / API / parsing (naast de standaardlib urllib/http.client) --
    "requests", "beautifulsoup4", "lxml", "huggingface-hub",

    # -- Algemene hulp-packages --
    "tqdm", "joblib", "cloudpickle", "pyyaml", "jsonschema",
    "python-dateutil", "pytz", "click", "rich", "colorama", "attrs",
    "typing-extensions", "packaging",
}


def normalize(package_spec: str) -> str:
    """'torch==2.1.0' / 'torch[extra]>=2.0' / 'Torch' -> 'torch' -- pip-
    packagenamen zijn case-insensitive en '_'/'-' zijn onderling verwisselbaar
    (PEP 503), dus normaliseer ook dat voor een eerlijke vergelijking."""
    import re
    m = re.match(r"^([A-Za-z0-9][A-Za-z0-9._-]*)", package_spec.strip())
    name = m.group(1) if m else package_spec.strip()
    return name.lower().replace("_", "-")


ALLOWED_PACKAGES_NORMALIZED: set[str] = {normalize(p) for p in ALLOWED_PACKAGES}
