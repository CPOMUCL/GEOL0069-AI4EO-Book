"""Build the static book without executing any teaching code."""
import subprocess
import sys
from pathlib import Path
from weekly import OUTPUT, prepare_downloads

import yaml
import sphinx_book_theme
import pydata_sphinx_theme

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
BUILD = BOOK / "_build"


def read(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def course_context():
    course = read(BOOK / "course.yml")
    remote = course.get("archive_base_url")
    parts = read(BOOK / "_toc.yml")["parts"]
    weeks, lessons = [], {}
    for part in parts:
        if not part["chapters"][0]["file"].startswith("week"):
            continue
        key = part["chapters"][0]["file"].split("/")[0]
        week = dict(course["weeks"][key], key=key, number=key[4:],
                    name=part["caption"].split(" · ")[-1], chapters=part["chapters"])
        filename = f"GEOL0069-Week-{week['number']}.zip"
        week["download"] = None
        if remote:
            week["download"] = remote.rstrip("/") + "/" + filename
        elif (ROOT / "materials").is_dir():
            week["download"] = "downloads/" + filename
        week["remote"] = bool(remote)
        archive = OUTPUT / filename
        if not remote and archive.is_file():
            week["size"] = f"{archive.stat().st_size / 1e6:.0f} MB"
        weeks.append(week)
        for chapter in part["chapters"]:
            lessons[chapter["file"]] = dict(week=week, title=chapter["title"])
    return dict(weeks=weeks, lessons=lessons, chapter_count=len(lessons))


def main():
    prepare_downloads(course_context(), read(BOOK / "course.yml").get("archive_base_url"))
    config = read(BOOK / "_config.yml")
    for theme in (sphinx_book_theme, pydata_sphinx_theme):
        components = Path(theme.__file__).parent / "theme" / theme.__name__ / "components"
        config["sphinx"]["config"]["templates_path"].append(str(components))
    config["sphinx"]["config"]["html_context"] = course_context()
    BUILD.mkdir(exist_ok=True)
    generated = BUILD / "course-config.yml"
    generated.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
    subprocess.run([str(Path(sys.executable).with_name("jupyter-book")), "build", "book",
                    "--config", str(generated), "--all"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
