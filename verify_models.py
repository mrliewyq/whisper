"""Verify the supplied release assets without downloading anything."""
from pathlib import Path
import hashlib,sys
folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'assets'
checks=Path(__file__).with_name('SHA256SUMS.txt')
failed=[]
for line in checks.read_text().splitlines():
 expected,name=line.split('  ',1);path=folder/name
 if not path.is_file():failed.append(name+' (missing)');continue
 h=hashlib.sha256()
 with path.open('rb') as f:
  while chunk:=f.read(1024*1024):h.update(chunk)
 if h.hexdigest()!=expected:failed.append(name+' (checksum mismatch)')
if failed:raise SystemExit('\n'.join(failed))
print('All release assets match their SHA-256 checksums.')
