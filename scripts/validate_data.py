"""Validate public data; run from any directory. No network access."""
from pathlib import Path
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

class UniqueLoader(yaml.SafeLoader):
    pass

def mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise ValueError(f"Duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)

def load(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)

def check(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    for p in DATA.rglob("*.yaml"):
        load(p)
    for p in (ROOT / "i18n").glob("*.yaml"):
        load(p)
    students = load(DATA / "students.yaml")
    counts = students["counts"]
    check(set(counts) == {"d3","d2","d1","m2","m1","b4","b3","research_student"}, "Unexpected student count keys")
    for key, value in counts.items():
        check(value is None or type(value) is int and value >= 0, f"Invalid count: {key}")
    check(all(v is None for v in counts.values()) or bool(students["updated"]), "Student counts require an updated date")
    for item in load(DATA / "careers.yaml")["organizations"]:
        check(set(item) <= {"name", "name_en"} and bool(item.get("name")), "Careers must contain organization names only")
    for p in (DATA / "theses").glob("*.yaml"):
        obj = load(p)
        check(str(obj["academic_year"]) == p.stem, f"Year mismatch: {p.name}")
        for group in ("master", "bachelor"):
            for item in obj[group]:
                check(set(item) <= {"title", "title_en", "language"} and bool(item.get("title")) and item.get("language", "ja") in {"ja", "en"}, f"Theses must contain titles only: {p.name}")
    area_ids = {a["id"] for a in load(DATA / "research_areas.yaml")["areas"]}
    faculty_ids = {a["id"] for a in load(DATA / "faculty.yaml")["faculty"]}
    refs = set()
    for source in sorted(faculty_ids | {"manual"}):
        for item in load(DATA / "publications" / f"{source}.yaml")["items"]:
            ref = f'{source}:{item["id"]}'
            check(re.fullmatch(r"[A-Za-z0-9_-]+", item["id"]), f"Invalid ID: {ref}")
            check(ref not in refs, f"Duplicate record ID: {ref}")
            refs.add(ref)
            check(bool(item["title"]) and type(item["year"]) is int, f"Invalid title/year: {ref}")
            check(item["type"] in {"journal","international-conference","domestic-conference","book","misc","presentation","other"}, f"Invalid publication type: {ref}")
            check(item["language"] in {"ja","en","other"}, f"Invalid publication language: {ref}")
    project_ids = set()
    for p in (ROOT / "content" / "projects").rglob("*.md"):
        if p.name.startswith("_index"):
            continue
        raw = p.read_text(encoding="utf-8")
        parts = raw.split("---", 2)
        check(len(parts)==3 and not parts[0].strip(), f"YAML front matter required: {p}")
        meta = yaml.load(parts[1], Loader=UniqueLoader)
        if meta.get("draft") and not meta.get("project_id"):
            continue
        pid = meta["project_id"]
        check(re.fullmatch(r"[a-z0-9][a-z0-9-]*", pid), f"Invalid project ID: {p}")
        check(bool(meta["areas"]) and set(meta["areas"]) <= area_ids, f"Invalid project areas: {p}")
        check(meta["status"] in {"active","open-topic","completed"}, f"Invalid project status: {p}")
        project_ids.add(pid)
    ann = load(DATA / "publications" / "annotations.yaml")
    for ref in ann["representative"]:
        check(ref in refs, f"Unknown representative publication: {ref}")
    for pid, items in ann["projects"].items():
        check(pid in project_ids, f"Unknown project: {pid}")
        for ref in items:
            check(ref in refs, f"Unknown related publication: {ref}")
    print(f"Data OK: {len(area_ids)} research areas; {len(faculty_ids)} faculty; {len(refs)} publication records; {len(project_ids)} project IDs")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
