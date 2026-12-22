"""Check the built book locally. Never contact external services."""
from zipfile import ZipFile
from weekly import OUTPUT, members
from urllib.parse import unquote, urlsplit
import re
from bs4 import BeautifulSoup
from build import BOOK, BUILD, course_context

html = BUILD / "html"
context = course_context()
lessons = context["lessons"]
anchors, links, failures = {}, [], []
count = 0
for name in ["intro", "references", "search", *lessons]:
    path = html / (name + ".html")
    page = BeautifulSoup(path.read_text(), "html.parser")
    anchors[path] = {tag["id"] for tag in page.select("[id]")}
    for tag in page.select("[href],[src],[action]"):
        target = tag.get("href") or tag.get("src") or tag.get("action")
        if target and not target.startswith(("https:", "http:", "data:", "mailto:", "//")):
            links.append((path, target))
    for tag in page.select("[style]"):
        for target in re.findall(r"url\(['\"]?([^'\")]+)", tag["style"]):
            links.append((path, target))
    assert len(page.select('script[src$="course.js"]')) == 1, name
    if name == "search":
        assert page.select_one("#search-results")
    if name in lessons:
        lesson = lessons[name]
        assert page.select_one("article section"), name
        week = lesson["week"]
        assert not page.select_one("a.colab"), name
        assert "Open in Colab" not in page.get_text(), name
        assert page.select_one(".week-materials")["href"] == week["materials"], name
        source = html / "_sources" / (name + ".ipynb")
        assert source.read_bytes() == (BOOK / (name + ".ipynb")).read_bytes(), name
        if week["download"]:
            link = page.select_one(".lesson-tools a[download]")
            expected = week["download"] if week["remote"] else "../" + week["download"]
            assert link["href"] == expected, name
            count += 1
        else:
            assert not page.select_one(".week-download"), name

home = BeautifulSoup((html / "intro.html").read_text(), "html.parser")
for week in context["weeks"]:
    url = week["download"]
    if not url:
        assert home.select_one(f'.folders a[href="{week["materials"]}"]'), week["key"]
        continue
    assert home.select_one(f'.folders a[download][href="{url}"]')
    if week["remote"]:
        continue
    path = html / url
    assert path.parent == OUTPUT
    prefix = path.stem + "/"
    with ZipFile(path) as z:
        sources = members(week)
        assert sorted(z.namelist()) == sorted([prefix + "START-HERE.txt"] + [prefix + n for n in sources])
        for name, src in sources.items():
            assert z.getinfo(prefix + name).file_size == src.stat().st_size, name
            if name.endswith(".ipynb"):
                assert z.read(prefix + name) == src.read_bytes(), name
        assert z.testzip() is None, path

for path, target in links:
    parts = urlsplit(target)
    file = (path.parent / unquote(parts.path)).resolve() if parts.path else path
    if not file.is_file() or (parts.fragment and file in anchors and unquote(parts.fragment) not in anchors[file]):
        failures.append(f"{path.relative_to(html)} -> {target[:160]}")
print(f"{len(lessons)} notebooks, {count} weekly download buttons, {len(links)} internal links and assets")
if failures:
    raise SystemExit("\n".join(sorted(set(failures))))
print("All local checks passed.")
