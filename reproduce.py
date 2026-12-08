from pathlib import Path
import hashlib, json, sys
root=Path(__file__).resolve().parent
if len(sys.argv)!=2: raise SystemExit('Pass the main.tex file from the arXiv v1 source archive as the only argument.')
source=Path(sys.argv[1]).read_bytes()
expected=json.loads((root/'source-passages.json').read_text())
assert hashlib.sha256(source).hexdigest()==expected['main_tex_sha256'], 'Expected the frozen arXiv v1 main.tex'
lines=source.decode().splitlines()
for line,fragment in expected['locations']:
    assert fragment in lines[line-1], (line,fragment)
    print(line,fragment)
