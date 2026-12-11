"""Build the upload package for shared hosting (GoDaddy, BigRock, cPanel).

    python3 tools/package_site.py

Rebuilds the shared header/footer and sitemap, runs the site and speed checks, then writes dist/utsaaha-site.zip with only what the live site
needs: pages, assets, .htaccess, robots.txt, sitemap.xml, llms.txt, icons.
Left out: notes/ (client transcripts), tools/, README files, the master logo,
unused placeholder art and anything not referenced.

To publish: cPanel > File Manager > public_html > Upload the zip > Extract.

    python3 tools/package_site.py --site-dir _site

is what the GitHub Pages workflow runs: it only checks (the pages must already
be built and committed) and copies the same files into a folder, so notes/ and
tools/ are never published there either.
"""

import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
ZIP = DIST / "utsaaha-site.zip"

TOP_FILES = [
    ".htaccess", "404.html", "index.html", "robots.txt", "sitemap.xml", "llms.txt",
    "site.webmanifest", "favicon.ico", "favicon.svg", "apple-touch-icon.png",
]
PAGE_DIRS = ["collections", "contact", "exhibitions", "our-story", "our-team"]
SKIP_DIRS = {"placeholders"}
SKIP_FILES = {"logo-clean.png", "CREDITS.md", "PHOTO-SOURCES.md"}


def run(*cmd):
    result = subprocess.run([sys.executable, *cmd], cwd=ROOT)
    if result.returncode:
        sys.exit(f"Stopped: {' '.join(cmd)} failed")


def site_files() -> list[Path]:
    files = [ROOT / f for f in TOP_FILES if (ROOT / f).exists()]
    files += [ROOT / d / "index.html" for d in PAGE_DIRS]
    for path in sorted((ROOT / "assets").rglob("*")):
        if path.is_file() and path.name not in SKIP_FILES and not SKIP_DIRS & set(path.relative_to(ROOT).parts):
            files.append(path)
    return files


def main():
    site_dir = sys.argv[sys.argv.index("--site-dir") + 1] if "--site-dir" in sys.argv else None
    if site_dir:
        run("tools/build_partials.py", "--check")
    else:
        run("tools/build_partials.py")
        run("tools/make_sitemap.py")
    run("tools/check_site.py")
    run("tools/check_perf.py")

    files = site_files()
    size = sum(p.stat().st_size for p in files)
    if site_dir:
        out = Path(site_dir).resolve()
        shutil.rmtree(out, ignore_errors=True)
        for path in files:
            dest = out / path.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
        print(f"{site_dir}: {len(files)} files, {size / 1e6:.1f} MB")
        return

    DIST.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            zf.write(path, path.relative_to(ROOT).as_posix())
    print(f"{ZIP.relative_to(ROOT)}: {len(files)} files, {size / 1e6:.1f} MB unpacked, {ZIP.stat().st_size / 1e6:.1f} MB zipped")


if __name__ == "__main__":
    main()
