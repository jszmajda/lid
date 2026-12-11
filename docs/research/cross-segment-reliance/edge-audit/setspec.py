"""Replace a spec line's text by ID (keeps its marker), or delete it. Usage from Python: set(path, ID, text) / delete(path, ID)."""
import re
from pathlib import Path

def set_(path, sid, text, marker=None):
    p = Path(path); s = p.read_text()
    pat = re.compile(r"^- `\[(.)\]` \*\*%s\*\*: .*$" % re.escape(sid), re.M)
    m = pat.findall(s)
    assert len(m) == 1, (sid, len(m))
    s = pat.sub(lambda mm: "- `[%s]` **%s**: %s" % (marker or mm.group(1), sid, text), s)
    p.write_text(s)

def delete(path, sid):
    p = Path(path); s = p.read_text()
    pat = re.compile(r"^- `\[.\]` \*\*%s\*\*: .*\n" % re.escape(sid), re.M)
    assert len(pat.findall(s)) == 1, sid
    p.write_text(pat.sub("", s))
