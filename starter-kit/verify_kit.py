"""Verify the exact bytes of the extracted ground-only kit. No hardware."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/"kit-manifest.json").read_text(encoding="utf-8"))
for path, info in manifest["files"].items():
    p=root/path
    if not p.is_file():
        raise SystemExit(f"Missing {path}")
    data=p.read_bytes()
    if len(data)!=info["size_bytes"] or hashlib.sha256(data).hexdigest()!=info["sha256"]:
        raise SystemExit(f"Wrong bytes: {path}")
print(f"PASS: {len(manifest['files'])} kit files match; physical evidence not tested.")
