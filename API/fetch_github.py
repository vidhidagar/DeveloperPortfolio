import json
import urllib.request

url = "https://api.github.com/users/vidhidagar"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))

output = {
    "login": data.get("login"),
    "name": data.get("name"),
    "public_repos": data.get("public_repos")
}
with open("API/response.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)

print(json.dumps(output, indent=2))
