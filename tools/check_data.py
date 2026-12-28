"""Checks the data files after every edit. GitHub runs it for you (Actions tab)."""
import datetime, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, todos = [], []
GRAPHICS = {"layers", "network", "recovery", "rings"}
groups, sponsors = [], {}

RULES = {  # file: fields every entry must have
    "news": ["date", "text"], "career": ["years", "title", "place"], "highlights": ["title", "text"],
    "publications": ["title", "authors", "venue", "year", "type"], "teaching": ["code", "title"],
    "awards": ["year", "title"], "service": ["role", "place"], "explore": ["title", "url"],
    "resources": ["group", "items"], "navigation": ["label"], "istar/areas": ["title", "text", "graphic"],
    "istar/projects": ["title", "sponsors", "years", "status"], "istar/people": ["name", "group"],
}

def load(name):
    path = ROOT / "_data" / f"{name}.yml"
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"{path.name}: the file is missing")
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f"near line {mark.line + 1}" if mark else ""
        errors.append(f"{path.name}: cannot be read {where}. Common causes: a colon inside text without "
                      f"\"quotes\" around it, a missing quote, or spaces that do not line up.")

def walk(name, value, label=""):
    if isinstance(value, dict):
        for k, v in value.items():
            if k in ("link", "url", "photo", "logo", "github") and v:
                v = str(v)
                if v.startswith("/"):
                    v = v.split("#")[0]
                    if re.search(r"\.\w{2,4}$", v) and not (ROOT / v.lstrip("/")).exists():
                        errors.append(f"{name}.yml: {k} points to {v}, but that file was not uploaded")
                elif not re.match(r"(https?://|mailto:)\S+$", v):
                    errors.append(f"{name}.yml: {k} should start with https:// or / but is \"{v}\"")
            walk(name, v, k)
    elif isinstance(value, list):
        for v in value:
            walk(name, v, label)
    elif isinstance(value, str) and "TODO" in value:
        todos.append(f"{name}.yml: {value}")

for name in ["profile", "istar/lab", "istar/groups", "istar/sponsors", *RULES]:
    data = load(name)
    if data is None:
        continue
    walk(name, data)
    if name == "istar/groups":
        groups = data
    if name == "istar/sponsors":
        sponsors = data
    if name not in RULES:
        continue
    if not isinstance(data, list):
        errors.append(f"{name}.yml: each entry should start with a dash and a space")
        continue
    for i, item in enumerate(data, 1):
        if not isinstance(item, dict):
            errors.append(f"{name}.yml: entry {i} is not filled in correctly")
            continue
        who = f"{name}.yml, entry {i} ({str(item.get('title') or item.get('name') or item.get('text') or item.get('label') or '')[:45]})"
        for field in RULES[name]:
            if item.get(field) in (None, ""):
                errors.append(f"{who}: \"{field}\" is missing")
        if name == "news" and not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", str(item.get("date"))):
            errors.append(f"{who}: date should look like \"2027-01\"")
        if name == "publications":
            if item.get("type") not in ("journal", "conference", "chapter"):
                errors.append(f"{who}: type should be journal, conference or chapter")
            if not isinstance(item.get("year"), int) or not 1990 < item["year"] < datetime.date.today().year + 3:
                errors.append(f"{who}: year should be a number such as 2027, without quotes")
            for field in ("status", "award", "link"):
                if not isinstance(item.get(field), str):
                    errors.append(f"{who}: \"{field}\" is missing; write {field}: \"\" if it is empty")
        if name == "istar/people":
            if item.get("group") not in groups:
                errors.append(f"{who}: group should be one of: {', '.join(groups)}")
            for field in ("photo", "link"):
                if not isinstance(item.get(field), str):
                    errors.append(f"{who}: \"{field}\" is missing; write {field}: \"\" if it is empty")
        if name == "istar/projects" and item.get("status") not in ("current", "completed"):
            errors.append(f"{who}: status should be current or completed")
        if name == "istar/projects":
            for code in item.get("sponsors") if isinstance(item.get("sponsors"), list) else ["(write sponsors like [NSF])"]:
                if code not in sponsors:
                    errors.append(f"{who}: sponsor {code} is not in sponsors.yml")
        if name == "istar/areas" and item.get("graphic") not in GRAPHICS:
            errors.append(f"{who}: graphic should be one of: {', '.join(sorted(GRAPHICS))}")

if todos:
    print(f"{len(todos)} TODO placeholders are still open:")
    print("\n".join("  - " + t for t in todos))
if errors:
    print(f"\n{len(errors)} problems to fix:")
    for e in errors:
        print(f"::error::{e}")
    sys.exit(1)
print("\nAll data files look good.")
