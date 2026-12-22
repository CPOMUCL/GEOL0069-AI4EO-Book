"""Create one student download per week, using an explicit list of teaching files."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
OUTPUT = BOOK / "_build/html/downloads"
MANIFEST = Path(__file__).with_name("materials.yml")
ASSETS = {
    "week01": ["images/" + name + ".png" for name in (
        "example_interface", "admin_interface", "url_interface", "iris_interface2",
        "iris_interface1", "Interface")] + ["maps/iris.html"],
    "week03": ["images/cloud_int.png", "images/api_int.png"],
    "week05": ["images/S2_overlap_region_with_zoom.png", "images/S3_overlap_region_with_zoom.png",
               "images/S3S2KDtree.png"],
}


def members(week):
    key = week["key"]
    sources = [c["file"] + ".ipynb" for c in week["chapters"]]
    sources.extend("_static/" + asset for asset in ASSETS.get(key, []))
    files = {name: BOOK / name for name in sources}
    base = (ROOT / "materials" / key).resolve()
    entries = yaml.safe_load(MANIFEST.read_text())[key]
    for name, size in entries.items():
        file = (base / name).resolve()
        if not file.is_relative_to(base) or ".." in Path(name).parts or file.stat().st_size != size:
            raise ValueError(f"Unexpected path or file size for {file}")
        files["data/" + name] = file
    return files


def instructions(week, files):
    return "\n".join([
        f"GEOL0069 | Week {week['number']} | {week['name']}", "",
        "Keep this extracted folder together. Upload it to your own Google Drive",
        "under GEOL0069 and open the numbered notebooks in order with Colab.",
        "Set the input paths to the data folder in your own copy. Save results in",
        "a separate folder in Drive and keep your original inputs unchanged.", "",
        week["note"], "", "Shared teaching materials", week["materials"], "",
        "Files in this download", *files, "",
    ])


def pack(week):
    prefix = "GEOL0069-Week-" + week["number"]
    path = OUTPUT / (prefix + ".zip")
    files = members(week)
    inputs = [*files.values(), Path(__file__), MANIFEST, BOOK / "course.yml", BOOK / "_toc.yml"]
    if not path.exists() or any(f.stat().st_mtime_ns > path.stat().st_mtime_ns for f in inputs):
        tmp = path.with_suffix(".zip.part")
        with ZipFile(tmp, "w", ZIP_DEFLATED, compresslevel=1) as archive:
            archive.writestr(prefix + "/START-HERE.txt", instructions(week, files))
            for name, file in files.items():
                archive.write(file, prefix + "/" + name)
        tmp.replace(path)
    print(f"{path.name} ({path.stat().st_size / 1e6:.1f} MB)", flush=True)


def prepare_downloads(context, remote):
    if remote or not (ROOT / "materials").is_dir():
        return
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as workers:
        list(workers.map(pack, context["weeks"]))
