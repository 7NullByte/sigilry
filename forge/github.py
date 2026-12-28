import json, os, re, time, urllib.request

_cache = {}

def get(path):
    hit = _cache.get(path)
    if hit and hit[0] > time.time():
        return hit[1]
    headers = {"User-Agent": "sigilry", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=headers), timeout=8) as r:
        data = json.load(r)
    if len(_cache) > 200:
        _cache.clear()
    _cache[path] = (time.time() + 600, data)
    return data

def fetch(metric, q):
    """Return (label, message, icon) for a live GitHub badge."""
    if metric in ("followers", "repos"):
        user = q.get("user", "")
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", user):
            raise ValueError("add user=NAME")
        key = "followers" if metric == "followers" else "public_repos"
        return metric, str(get("users/" + user)[key]), "star"
    repo = q.get("repo", "")
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}/(?!\.\.?$)[A-Za-z0-9_.-]{1,100}", repo):
        raise ValueError("add repo=OWNER/NAME")
    if metric == "release":
        return "release", str(get(f"repos/{repo}/releases/latest")["tag_name"]), "rocket"
    data = get("repos/" + repo)
    values = {
        "stars": ("stars", data.get("stargazers_count"), "star"),
        "forks": ("forks", data.get("forks_count"), "git"),
        "issues": ("open issues + PRs", data.get("open_issues_count"), "bug"),
        "watchers": ("watchers", data.get("subscribers_count"), "sun"),
        "license": ("license", (data.get("license") or {}).get("spdx_id") or "none", "book"),
        "language": ("language", data.get("language") or "unknown", "code"),
        "lastcommit": ("last push", str(data.get("pushed_at") or "")[:10], "check"),
        "size": ("repo size", f'{data.get("size", 0) / 1024:.1f} MB', "box"),
    }
    label, message, icon = values[metric]
    return label, str(message), icon
