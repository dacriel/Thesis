
import urllib.request
try:
    resp = urllib.request.urlopen("https://huggingface.co", timeout=10)
    print("GELUKT, statuscode:", resp.status)
except Exception as e:
    print("GEFAALD:", type(e).__name__, e)
