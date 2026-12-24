"""Reconstruct the NAME24 archives from the verified GOLD03 members on Windows with Python 3.13."""
import hashlib,json,zipfile,io
from pathlib import Path
here=Path(__file__).resolve().parent
def digest(data):return hashlib.sha256(data).hexdigest().upper()
def restore(kind):
    expected,name=next(line.split() for line in (here/'SHA256SUMS.txt').read_text().splitlines() if kind in line)
    dest=here/name
    if dest.exists():
        if digest(dest.read_bytes())!=expected:raise ValueError('Move the conflicting file before restoring '+name)
        return
    buf=io.BytesIO()
    native=kind=='Native'
    with zipfile.ZipFile(here.parent/name) as old,zipfile.ZipFile(buf,'w',8,compresslevel=3) as out:
        index=json.loads(old.read('SOURCE-SHA256.json')) if native else {}
        for j,n in enumerate(old.namelist()):
            override=here/kind/n
            data=old.read(n)
            if override.is_file():
                data=override.read_bytes()
            elif native and n=='SOURCE-SHA256.json':
                data=(json.dumps(index,indent=2)+'\n').encode()
            elif not native and n.endswith('.exe'):
                data=apply_delta(data,override.with_suffix('.delta64'))
            if native and n in index:index[n]=digest(data)
            stamp=(2026,12,24,15,1,46 if j<2848 else 48) if native else (2026,12,24,15,3,24)
            item=zipfile.ZipInfo(n,stamp)
            item.create_system=0
            out.writestr(item,data,compress_type=8,compresslevel=3)
    if digest(buf.getvalue())!=expected:raise ValueError('Unexpected NAME24 digest for '+name+' '+digest(buf.getvalue()))
    with dest.open('xb') as f:f.write(buf.getvalue())
    print('Verified NAME24',name,expected)


restore("Native")
