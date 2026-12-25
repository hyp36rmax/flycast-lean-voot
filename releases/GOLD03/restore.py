from pathlib import Path
import hashlib
root = Path(__file__).resolve().parent
archives = {
  "ProjectOT-RC2-GOLD03-Native-Source.zip": [
    25,
    "A3E7252A4CE426911C9BC208A22CD1AB0D9E943D1C482D42A0407E226C697ACE"
  ]
}
for name, (count, expected) in archives.items():
    dest = root / name
    if count:
        data = b''.join((root / 'parts' / f'{name}.{i:03}').read_bytes() for i in range(count))
    else:
        data = dest.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected.lower():
        raise SystemExit(f'Checksum mismatch for {name}')
    if not dest.exists():
        with dest.open('xb') as f:
            f.write(data)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != expected.lower():
        raise SystemExit(f'Existing file differs. Move it before restoring {name}')
    print('Verified', name, expected)

import runpy
runpy.run_path(str(root/"NAME24"/"assemble.py"))
# Retain previous filenames for offline recovery and older build scripts.
target = root / "AJIM01"
expected, name = (target / "SHA256SUMS.txt").read_text().split()
data = (root / "NAME24" / "ProjectOT-RC2-GOLD03-Native-Source.zip").read_bytes()
if hashlib.sha256(data).hexdigest() != expected.lower():
    raise ValueError("RC2 source checksum mismatch")
dest = target / name
if dest.exists():
    if dest.read_bytes() != data:
        raise ValueError(f"Conflicting file {dest}")
else:
    with dest.open("xb") as out:
        out.write(data)
print("Verified", name, expected)
