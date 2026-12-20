"""Read Express source and Git history only. Run with Python 3.9+ and Git."""
import json
import re
import subprocess
import sys
from pathlib import Path

LOCAL = "cd7d4397c398a3f3ecadeaf9ef6ac1377bd414c4"
INDEX = "43fca52d28a422c8be48fd489cbd4f2d6152bab6"
CHANGE = "4c4f3ea1059319d217dbb8177dfec902d2917424"
REPO = Path(sys.argv[1])


def git(*args):
    return subprocess.check_output(
        ["git", "-C", str(REPO), *args], encoding="utf-8"
    ).strip()


def read(revision, path):
    return git("show", revision + ":" + path)


def matches(revision, path, pattern):
    lines = read(revision, path).splitlines()
    for number, line in enumerate(lines, 1):
        if re.search(pattern, line):
            print(f"{path}:{number}  {line.strip()}")


print("A   LOCAL CHECKOUT   " + LOCAL)
manifest = json.loads(read(LOCAL, "package.json"))
print(manifest["name"], manifest["version"], "router", manifest["dependencies"]["router"])
print("Core files:", ", ".join(git("ls-tree", "-r", "--name-only", LOCAL, "lib").splitlines()))
print("Test folder:", git("cat-file", "-t", LOCAL + ":test"))
matches(LOCAL, "index.js", "module.exports")
print("Root index.js line count:", len(read(LOCAL, "index.js").splitlines()))
matches(LOCAL, "package.json", r'"router":|"test":|"index.js"')
matches(LOCAL, "lib/application.js", r"this\.router[;.]|app\.route =")
for i, line in enumerate(read(LOCAL, "lib/response.js").splitlines(), 1):
    if 237 <= i <= 251:
        print(f"lib/response.js:{i}  {line.strip()}".rstrip())
matches(LOCAL, "lib/express.js", r"createApplication|app\.init|app\.handle")
matches(LOCAL, "lib/application.js", r"new Router|app\.handle =|this\.router\.handle|app\.use =|app\.listen =")
matches(LOCAL, "lib/response.js", r"res\.json =|return this\.send\(body\)")

print("\nB   GIT TREE   twelve commits from the v5.1.0 tip")
log = git("log", "-12", "--format=%H %s", LOCAL).splitlines()
for term in ("serve-static", "qa-no-such-msg-614"):
    hits = [entry for entry in log if term in entry]
    print(f"{term}  {len(hits)} matches", *hits)
print(git("show", "--format=", "--numstat", CHANGE))
for rev in [CHANGE + "^", CHANGE]:
    dep = json.loads(read(rev, "package.json"))["dependencies"]["serve-static"]
    print(rev, "serve-static", dep)

print("\nC   GRAPH   " + INDEX)
for path in ["index.js", "examples/route-map/index.js", "examples/route-middleware/index.js",
             "lib/express.js", "lib/application.js", "lib/response.js"]:
    matches(INDEX, path, r"^var .*require\(" if path == "lib/application.js" else r"require\('\.")
print("\nD   FUNCTIONS   lib as a negative control")
print("Indexed lib files:", ", ".join(git("ls-tree", "-r", "--name-only", INDEX, "lib").splitlines()))
for path in ["lib/request.js", "lib/response.js"]:
    matches(INDEX, path, r"app\.get\(")
print("Overload branch in lib/application.js")
for i, line in enumerate(read(INDEX, "lib/application.js").splitlines(), 1):
    if 471 <= i <= 480:
        print(f"{i} {line}".rstrip())
print("\nE   FUNCTIONS   real route registrations as a positive control")
for path in ["examples/content-negotiation/index.js", "examples/content-negotiation/users.js"]:
    matches(INDEX, path, r"app\.get\(|require\(")
