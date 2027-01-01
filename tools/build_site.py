#!/usr/bin/env python3
"""Build the YAM Source site: build_site.py <make_source.py from jinsb> <output folder>

Every tweak must be listed in source/verified.json as
  "<id>": {"version": "1.0", "sha256": "<sha256 of tweak.js>", "tested": "<device, iOS version, date>"}
Anything unlisted, or changed since it was verified, stops the build.
"""
import hashlib, json, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "source"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    generator, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    verified = load(SRC / "verified.json")
    tweaks = [d for d in sorted((SRC / "tweaks").iterdir()) if d.is_dir()]
    for d in tweaks:
        package = load(d / "package.json")
        digest = hashlib.sha256((d / "tweak.js").read_bytes()).hexdigest()
        entry = verified.get(package["id"], {})
        if (entry.get("version"), entry.get("sha256")) != (package["version"], digest) or not entry.get("tested"):
            sys.exit(f"{d.name}: not verified at this version and content; refusing to publish")

    if out.exists():
        sys.exit(f"{out} already exists; choose a new folder")
    if tweaks:
        subprocess.run([sys.executable, str(generator), str(SRC), "-o", str(out)], check=True)
    else:  # the upstream generator refuses an empty source; the app accepts one
        out.mkdir(parents=True)
        source = load(SRC / "source.json")
        source["packages"] = []
        (out / "repo.json").write_text(json.dumps(source, ensure_ascii=False, indent=1), encoding="utf-8")
        shutil.copyfile(SRC / "icon.png", out / "icon.png")
    shutil.copyfile(ROOT / "site" / "index.html", out / "index.html")
    print(f"{out}: {len(tweaks)} verified tweak(s)")


if __name__ == "__main__":
    main()
