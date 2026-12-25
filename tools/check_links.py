"""Vérifie que chaque fichier local et chaque ancre cités par le site existent."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

EXTERNAL = ("http:", "https:", "mailto:", "data:")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs = set(), []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id":
                self.ids.add(value)
            elif name in ("href", "src") and value:
                self.refs.append(value)


def main(root):
    page = Page()
    page.feed((root / "index.html").read_text(encoding="utf-8"))
    css = (root / "style.css").read_text(encoding="utf-8")
    files = [r for r in page.refs if not r.startswith(("#", *EXTERNAL))]
    files += re.findall(r'url\("([^"]+)"\)', css)
    errors = [f"fichier absent : {f}" for f in files if not (root / f).is_file()]
    errors += [
        f"ancre absente : {r}"
        for r in page.refs
        if r.startswith("#") and r[1:] not in page.ids
    ]
    for error in errors:
        print(f"::error::{error}")
    print(f"{len(files)} fichiers, {len(page.refs)} liens, {len(errors)} erreur(s)")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
