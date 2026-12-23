#!/usr/bin/env python3
"""Package theme-ios27-glass into a valid obox .oix archive."""
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "manifest.json"
DIST = ROOT / "dist"


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    ext_id = manifest["id"]
    version = manifest["version"]
    DIST.mkdir(parents=True, exist_ok=True)
    out_file = DIST / f"{ext_id}-{version}.oix"

    include_files = [
        "manifest.json",
        "extensions.js",
        "README.md",
        "i18n/zh-CN.json",
        "i18n/en-US.json",
        "i18n/ja-JP.json",
    ]

    with zipfile.ZipFile(out_file, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in include_files:
            src = ROOT / rel
            if src.exists():
                zf.write(src, arcname=rel)

    sha256 = hashlib.sha256(out_file.read_bytes()).hexdigest()
    (DIST / "SHA256SUMS.txt").write_text(
        f"{sha256}  {out_file.name}\n", encoding="utf-8"
    )
    print(f"Built {out_file} ({out_file.stat().st_size} bytes, sha256={sha256[:12]}...)")


if __name__ == "__main__":
    main()
