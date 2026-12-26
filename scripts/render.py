import datetime as dt, json, os, urllib.request

USER = "Waischbrot"
BIRTHDAY = dt.date(2005, 9, 11)
TOKEN = os.getenv("GITHUB_TOKEN")

def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None)
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)

def api(path):
    return call(f"https://api.github.com/{path}")

def gql(query, **variables):
    return call("https://api.github.com/graphql", {"query": query, "variables": variables})["data"]

today = dt.date.today()
age = today.year - BIRTHDAY.year - ((today.month, today.day) < (BIRTHDAY.month, BIRTHDAY.day))
user = api(f"users/{USER}")
created = dt.date.fromisoformat(user["created_at"][:10])

# commits + PRs, summed per year (contributionsCollection spans max one year)
commits = prs = 0
for year in range(created.year, today.year + 1):
    c = gql("""query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){
      contributionsCollection(from:$f,to:$t){totalCommitContributions restrictedContributionsCount
      totalPullRequestContributions}}}""",
      u=USER, f=f"{year}-01-01T00:00:00Z", t=f"{year}-12-31T23:59:59Z")["user"]["contributionsCollection"]
    commits += c["totalCommitContributions"] + c["restrictedContributionsCount"]
    prs += c["totalPullRequestContributions"]

stars = sum(r["stargazers_count"] for r in api(f"users/{USER}/repos?per_page=100&type=owner") if not r["fork"])

logs = []
for e in api(f"users/{USER}/events/public?per_page=50"):
    repo, ts = e["repo"]["name"], e["created_at"][:10]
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
for k, v in {"AGE": age, "COMMITS": commits, "PRS": prs, "STARS": stars,
             "SINCE": created.year, "DATE": today.isoformat(), "LOGS": "\n".join(logs)}.items():
    out = out.replace("{{" + k + "}}", str(v))
open("README.md", "w").write(out)
