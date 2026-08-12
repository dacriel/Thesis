
import urllib.request
try:
    resp = urllib.request.urlopen("https://example.com", timeout=10)
    print("GELUKT (dit MAG NIET gebeuren), statuscode:", resp.status)
except Exception as e:
    print("GEWEIGERD zoals verwacht:", type(e).__name__, e)
