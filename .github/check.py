"""Repository checks. Not part of the skill and never installed in a project."""
import posixpath
import re
import subprocess
import sys

files = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")[:-1]
errors = []
text = {}
for name in files:
    with open(name, "rb") as handle:
        data = handle.read()
    try:
        text[name] = data.decode("utf-8")
    except UnicodeDecodeError:
        errors.append(f"{name}: not reviewable text")

# Setup copies exactly these files, so the table must match the repository.
listed = re.findall(r"^\| `((?:next-landmark|templates)/[^`]+)` \|", text["SETUP.md"], re.M)
actual = [f for f in files if f.startswith(("next-landmark/", "templates/"))]
if sorted(listed) != sorted(actual):
    errors.append(f"SETUP.md: file table differs: {sorted(set(listed) ^ set(actual))}")

for name in (f for f in text if f.endswith(".md")):
    for link in re.findall(r"\]\(([^)\s]+)\)", text[name]):
        if link.startswith("http://"):
            errors.append(f"{name}: unencrypted link {link}")
        elif not link.startswith(("https://", "#")):
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), link.split("#")[0]))
            if target not in files:
                errors.append(f"{name}: broken link {link}")
    if re.search(r"/(?:home|Users)/[a-z]", text[name]):
        errors.append(f"{name}: contains a personal path")

skill = text["next-landmark/SKILL.md"]
if not re.match(r"---\nname: next-landmark\ndescription: \"[^\"]+\"\nversion: \d+\.\d+\.\d+\n", skill):
    errors.append("next-landmark/SKILL.md: invalid header")

print("\n".join(errors) or f"OK: {len(files)} files, {len(listed)} installed by setup")
sys.exit(bool(errors))
