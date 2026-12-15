#!/usr/bin/env python3
"""Check a Bonafide FAQ package (faq.tar.gz or extracted folder) for an onboarding final review.

Usage:
  python3 check_faq_package.py PACKAGE [--new "Property A" "Property B" ...] [--sor "Property A=487" ...]

PACKAGE is a .tar.gz/.zip file or an extracted folder containing llms.txt and faq/.
--new   property names added by the ticket (checked by name in llms.txt and by file).
--sor   expected System of Record row counts from Curation, to compare with question counts.

Checks (from the manual final review checklist, Orchestration section):
  - llms.txt lists every new property
  - every property in llms.txt has an HTML and an MD file; sitemap has entries for both
  - each new property's question count vs its System of Record count (QA item 2)
  - no blank answers
  - answers have a Sources line (product catalog answers may not; reported, not failed)
"""
import argparse, os, re, sys, tarfile, tempfile, zipfile


def slugify(name):
    s = name.lower().replace("&", " ").replace("'", "").replace("\u2019", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def extract(path):
    if os.path.isdir(path):
        return path
    dest = tempfile.mkdtemp(prefix="faqpkg-")
    if path.endswith((".tar.gz", ".tgz")):
        with tarfile.open(path) as t:
            for m in t.getmembers():
                if m.issym() or m.islnk() or m.name.startswith("/") or ".." in m.name.split("/"):
                    continue
                t.extract(m, dest)
    elif path.endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.startswith("/") or ".." in n.split("/"):
                    continue
                z.extract(n, dest)
    else:
        sys.exit(f"Unsupported package: {path}")
    return dest


def find_root(d):
    for root, dirs, files in os.walk(d):
        if "llms.txt" in files:
            return root
    sys.exit("llms.txt not found in package")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package")
    ap.add_argument("--new", nargs="*", default=[])
    ap.add_argument("--sor", nargs="*", default=[])
    a = ap.parse_args()

    root = find_root(extract(a.package))
    llms = open(os.path.join(root, "llms.txt"), encoding="utf-8").read()
    listed = re.findall(r"- \[([^\]]+)\]\(/faq/md/properties/([^)]+)\.md\)", llms)
    md_dir = os.path.join(root, "faq", "md", "properties")
    html_dir = os.path.join(root, "faq", "html", "properties")
    sitemap_path = os.path.join(root, "faq", "faq-sitemap.xml")
    sitemap = open(sitemap_path, encoding="utf-8").read() if os.path.exists(sitemap_path) else ""
    sor = dict(x.rsplit("=", 1) for x in a.sor)

    results = []

    def check(cid, ok, evidence):
        results.append((cid, "PASS" if ok is True else ("FAIL" if ok is False else ok), evidence))

    check("O-llms-count", True, f"llms.txt lists {len(listed)} properties")
    slugs = {name: slug for name, slug in listed}
    for name in a.new:
        check(f"O-llms:{name}", name in slugs, "listed" if name in slugs else "NOT listed in llms.txt")

    missing = []
    for name, slug in listed:
        for kind, d, ext in (("md", md_dir, ".md"), ("html", html_dir, ".html")):
            if not os.path.exists(os.path.join(d, slug + ext)):
                missing.append(f"{name} ({kind})")
        if sitemap and sitemap.count(f"/properties/{slug}.") < 1:
            missing.append(f"{name} (sitemap)")
    check("O-files", not missing, "all properties have HTML, MD and sitemap entries" if not missing else "missing: " + "; ".join(missing))

    for name in a.new:
        slug = slugs.get(name, slugify(name))
        f = os.path.join(md_dir, slug + ".md")
        if not os.path.exists(f):
            check(f"O-q:{name}", False, f"no MD file ({slug}.md)")
            continue
        txt = open(f, encoding="utf-8").read()
        q = len(re.findall(r"^Q: ", txt, re.M))
        blank = len(re.findall(r"^A:\s*$", txt, re.M))
        src = len(re.findall(r"^\s*Sources:", txt, re.M))
        check(f"O-blank:{name}", blank == 0, f"{blank} blank answers")
        if name in sor:
            exp = int(sor[name])
            close = abs(q - exp) <= max(2, round(exp * 0.02))
            check(f"O-count:{name}", close, f"questions {q} vs System of Record {exp}")
        else:
            check(f"O-count:{name}", "INFO", f"questions {q} (no --sor value given)")
        check(f"O-sources:{name}", "INFO", f"{src} of {q} answers have a Sources line (product catalog answers have none)")

    w = max(len(r[0]) for r in results)
    for cid, res, ev in results:
        print(f"{cid.ljust(w)}  {res:5}  {ev}")
    sys.exit(1 if any(r[1] == "FAIL" for r in results) else 0)


if __name__ == "__main__":
    main()
