import datetime as dt, json, os, urllib.request

USER = "Waischbrot"
BIRTHDAY = dt.date(2005, 9, 11)

def api(path):
    req = urllib.request.Request(f"https://api.github.com/{path}")
    if os.getenv("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)

today = dt.date.today()
age = today.year - BIRTHDAY.year - ((today.month, today.day) < (BIRTHDAY.month, BIRTHDAY.day))
user = api(f"users/{USER}")

logs = []
for e in api(f"users/{USER}/events/public?per_page=50"):
    repo = e["repo"]["name"]
    ts = e["created_at"][:10]
    if e["type"] == "PushEvent":
        logs.append(f"{ts}  push     {repo}")
    elif e["type"] == "CreateEvent" and e["payload"].get("ref_type") == "repository":
        logs.append(f"{ts}  create   {repo}")
    elif e["type"] == "PullRequestEvent":
        logs.append(f"{ts}  pr/{e['payload']['action']:<6}{repo}")
    if len(logs) == 3:
        break
if not logs:
    logs = [f"{today}  idle     nothing public lately, probably cooking"]

out = open("README.template.md").read()
for k, v in {"AGE": age, "REPOS": user["public_repos"], "FOLLOWERS": user["followers"],
             "DATE": today.isoformat(), "LOGS": "\n".join(logs)}.items():
    out = out.replace("{{" + k + "}}", str(v))
open("README.md", "w").write(out)
