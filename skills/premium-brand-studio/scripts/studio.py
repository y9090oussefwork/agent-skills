#!/usr/bin/env python3
"""Plan a brand project, resume numbered routes and audit the evidence. Python 3.9+."""
import argparse
import hashlib
import html
import json
import re
import stat
import sys
from pathlib import Path
from urllib.parse import quote
sys.dont_write_bytecode = True
from palette import check

AXES = ("idea", "signature", "type", "grid", "image", "gesture", "voice")
SECTIONS = ("strategy", "marks", "visual", "signature", "applications", "voice", "launch", "guide")
SHARED = ("brief", "evidence", "comparison")
IMAGES = (".png", ".jpeg", ".jpg", ".webp", ".svg")


def dump(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write("\n")


def load(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def linked(path):
    return path.is_symlink() or (
        sys.platform == "win32" and path.exists()
        and bool(path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    )


def file(root, item):
    if not isinstance(item, str) or not item.strip() or "\\" in item or ":" in item:
        raise ValueError("Specify a relative file using forward slashes")
    rel = Path(item)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Outside project")
    p = root
    for part in rel.parts:
        p = p / part
        if linked(p):
            raise ValueError("Use local files without links or junctions")
    base = root.resolve()
    p.resolve().relative_to(base)
    if not p.is_file() or p.stat().st_size == 0:
        raise ValueError("Missing or empty file")
    return p


def valid_number(n):
    if type(n) is not int or n < 1:
        raise ValueError("Count must be a positive integer")
    return n


def ids(count):
    width = max(3, len(str(count)))
    for i in range(1, count+1):
        yield f"R{i:0{width}d}"


def initialize(root, brand, count, lang):
    valid_number(count)
    if not brand.strip():
        raise ValueError("Provide a project name")
    root.mkdir(parents=True, exist_ok=False)
    dump(root / "project.json", {"brand":brand, "count":count, "language":lang,
          "shared":{key:"" for key in SHARED}})
    for name in ids(count):
        dest = root / name
        dest.mkdir()
        dump(dest / "route.json", {"id":name, "name":"", "axes":dict.fromkeys(AXES, ""),
            "preview":"", "palette":"palette.json", "files":{k:[] for k in SECTIONS},
            "reviewed":False, "review_note":"", "difference_note":""})


def norm(t):
    return " ".join(t.casefold().split()) if isinstance(t, str) else ""


def audit(root):
    project = load(file(root,"project.json"))
    n = valid_number(project.get("count"))
    if not norm(project.get("brand")):
        raise ValueError("Missing brand")
    issues, routes, seen, axes, views = [], {}, {}, {}, []
    for field in SHARED:
        try:
            file(root,project["shared"][field])
        except (OSError, KeyError, ValueError, TypeError):
            issues.append("shared/" + field)
    extra = sorted({p.name for p in root.iterdir() if re.fullmatch(r"R[0-9]+",p.name)} - set(ids(n)))
    if extra:
        issues.append("Unexpected route IDs " + ", ".join(extra))
    for rid in ids(n):
        route = root / rid
        errors = routes[rid] = []
        if linked(route):
            errors.append("Use a local route folder")
            continue
        try:
            r = load(file(root,rid+"/route.json"))
        except (OSError, ValueError, TypeError) as err:
            errors.append("route.json " + str(err))
            continue
        if r.get("id") != rid or not norm(r.get("name")):
            errors.append("ID or name")
        a = r.get("axes")
        if isinstance(a,dict) and all(norm(a.get(k)) for k in AXES):
            axes[rid] = ([norm(a[k]) for k in AXES],norm(r.get("difference_note")))
        else:
            errors.append("seven decisions")
        try:
            preview = file(route, r.get("preview"))
            if preview.suffix.lower() not in IMAGES:
                raise ValueError("Use a web image")
            digest = hashlib.sha256(preview.read_bytes()).hexdigest()
            if digest in seen:
                errors.append("duplicate preview of " + seen[digest])
            else:
                seen[digest] = rid
            views.append((rid,str(r.get("name","")),preview.relative_to(root).as_posix()))
        except (OSError, TypeError, ValueError):
            errors.append("preview")
        try:
            if not check(load(file(route,r.get("palette"))))["passed"]:
                errors.append("contrast")
        except (OSError, KeyError, ValueError, TypeError):
            errors.append("palette file or format")
        for section in SECTIONS:
            try:
                items = r["files"][section]
                if not isinstance(items,list) or not items:
                    raise ValueError("Empty group")
                for item in items:
                    path = file(route, item)
                    if path.resolve() == (route / "route.json").resolve():
                        raise ValueError("route.json cannot serve as evidence")
            except (OSError, ValueError, KeyError, TypeError):
                errors.append(section)
        if r.get("reviewed") is not True or not norm(r.get("review_note")):
            errors.append("visual review")
    previous, close = {}, []
    for rid,(current,note) in axes.items():
        nearest, distance = None, len(AXES)+1
        for prior, other in previous.items():
            d = sum(x != y for x, y in zip(current,other))
            if d < distance:
                nearest, distance = prior, d
            if d == 0:
                break
        previous[rid] = current
        if distance < 3:
            close.append([rid,nearest,distance])
            if distance == 0 or not note:
                routes[rid].append("compare with " + nearest)
    pending = {rid:err for rid,err in routes.items() if err}
    report = {"brand":project["brand"],"requested":n, "routes_passing_checks":n-len(pending),
        "next":next(iter(pending),None), "project_issues":issues,"pending":pending,
        "similar_routes":close,"checks_passed":not pending and not issues}
    return project, report, views


def gallery(project, report, views):
    escape = html.escape
    arabic = str(project.get("language","")).lower().startswith("ar")
    label = "مقارنة الاتجاهات" if arabic else "Direction comparison"
    lang = 'lang="ar" dir="rtl"' if arabic else 'lang="en" dir="ltr"'
    page = [f'<!doctype html><html {lang}><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
            "<title>"+escape(project["brand"])+" | "+label+"</title>",
            """<style>body{font:16px/1.55 system-ui;background:#f7f5f0;color:#232825;margin:4vw}
h1{font:500 clamp(2rem,5vw,4rem)/1.2 Georgia,serif;margin:.3em 0 .6em}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:2rem}
article{break-inside:avoid;overflow-wrap:anywhere}img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff}
a{color:inherit;text-decoration:none}a:focus-visible{outline:3px solid #28599f}
small{color:#8f3219}bdi{font-weight:600}h2{font-size:1.1rem}*{box-sizing:border-box}</style>""",
            f'<header>{label} · <bdi>{len(views)} / {report["requested"]}</bdi></header>',
            '<h1 dir="auto">'+escape(project["brand"])+'</h1>']
    if not report["checks_passed"]:
        page.append('<p>'+("نسخة قيد المراجعة" if arabic else "Review in progress")+'</p>')
    page.append("<main>")
    for rid,title,src in views:
        url = quote(src,safe="/")
        status = ("قيد المراجعة" if arabic else "Pending review") if rid in report["pending"] else ""
        image = f'<img loading="lazy" src="{url}" alt="{escape(title)}">'
        # Keep SVG in an image context. Opening it as a document can run scripts.
        if not src.lower().endswith(".svg"):
            image = f'<a href="{url}">{image}</a>'
        page.append(f'<article>{image}<h2><bdi>{rid}</bdi> · <bdi>{escape(title)}</bdi></h2>'
                    f'<small>{status}</small></article>')
    return "".join(page)+"</main></html>"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action",required=True)
    init = commands.add_parser("init")
    init.add_argument("directory",type=Path)
    init.add_argument("count",type=int)
    init.add_argument("--brand",required=True)
    init.add_argument("--lang",default="en")
    audit_cmd = commands.add_parser("audit")
    audit_cmd.add_argument("directory",type=Path)
    audit_cmd.add_argument("--gallery",help="New HTML filename inside project")
    args = parser.parse_args()
    try:
        if args.action == "init":
            initialize(args.directory,args.brand,args.count,args.lang)
            print(f"{args.count} route records created. Design work still required.")
            return 0
        project, report, views = audit(args.directory)
        if args.gallery:
            if not re.fullmatch(r"[A-Za-z0-9_-]+[.]html",args.gallery):
                raise ValueError("Choose a new simple filename ending in .html")
            with (args.directory/args.gallery).open("x",encoding="utf-8") as out:
                out.write(gallery(project,report,views))
        print(json.dumps(report,indent=2,ensure_ascii=False))
        return 0 if report["checks_passed"] else 1
    except (OSError,ValueError,TypeError,KeyError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
