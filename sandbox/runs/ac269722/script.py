
import urllib.request
try:
    resp = urllib.request.urlopen("https://huggingface.co", timeout=10)
    print("GELUKT (mag hier NIET), statuscode:", resp.status)
except Exception as e:
    print("Geen netwerk, zoals verwacht:", type(e).__name__, e)
