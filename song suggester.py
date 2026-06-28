import urllib.request
import json

url= "https://github.com/cyberboysumanjay/JioSaavnAPI"

resp=urllib.request.urlopen(url)
data=json.loads(resp.read().decode())
snm=data.get("song","unknown song")
sau=data.get("author","anonymous")
print(f"song:{song}")
print(f"artist:{author}")

