import json, urllib.request
url = "https://api.github.com/users/vidhidagar"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as r: d = json.loads(r.read().decode())
out = {"login": d.get("login"), "name": d.get("name"), "public_repos": d.get("public_repos")}
open("API/response.json", "w").write(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
