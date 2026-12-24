"""Find the functions in Rust source, with where each starts and ends. Just enough parsing for the tools here."""
import bisect
import glob
import os
import re


def mask(t):
    o=list(t); i=0; n=len(t); com=[]
    def blank(a,b):
        for k in range(a,b):
            if o[k]!='\n': o[k]=' '
    while i<n:
        c=t[i]
        if t.startswith('//',i):
            j=t.find('\n',i); j=n if j<0 else j; com.append((i,j)); blank(i,j); i=j
        elif t.startswith('/*',i):
            j=t.find('*/',i)+2; com.append((i,j)); blank(i,j); i=j
        elif c=='r' and re.match(r'r#*"',t[i:i+6]) and not (i and (t[i-1].isalnum() or t[i-1]=='_')):
            h=re.match(r'r(#*)"',t[i:i+6])[1]; j=t.find('"'+h,i+2+len(h))+1+len(h); blank(i+2+len(h),j-1-len(h)); i=j
        elif c=='"':
            j=i+1
            while t[j]!='"': j+=2 if t[j]=='\\' else 1
            blank(i+1,j); i=j+1
        elif c=="'":
            m=re.match(r"'(\\u\{[^}]*\}|\\.[^']*|[^'\\])'",t[i:i+14])
            if m: blank(i+1,i+m.end()-1); i+=m.end()
            else: i+=1
        else: i+=1
    return ''.join(o),com


ITEM=re.compile(r'\b(fn|struct|enum|trait|impl|mod|const|static|type|macro_rules!)\b\s*([A-Za-z_][A-Za-z0-9_]*)?')
def items(m):
    out=[]
    for x in ITEM.finditer(m):
        k,name=x[1],x[2]
        ls=m.rfind('\n',0,x.start())+1; pre=m[ls:x.start()]
        if k=='const' and name=='fn': continue
        if k!='fn' and not re.fullmatch(r'\s*(pub(\([a-z :]+\))?\s+)?(unsafe\s+)?',pre): continue
        if k=='fn' and not re.fullmatch(r'\s*(pub(\([a-z :]+\))?\s+)?((open|closed|spec|proof|exec|broadcast|const|unsafe|async|uninterp)(\([a-z]+\))?\s+)*',pre): continue
        # find body or ;
        d=0;j=x.end()
        while j<len(m):
            c=m[j]
            if c in '([': d+=1
            elif c in ')]': d-=1
            elif c==';' and d==0: end=j+1; body=None; break
            elif c=='{' and d==0:
                b=0;q=j
                while True:
                    if m[q]=='{': b+=1
                    elif m[q]=='}':
                        b-=1
                        if b==0: break
                    q+=1
                end=q+1; body=(j,q+1); break
            j+=1
        else: continue
        if k=='impl':
            h=re.sub(r'\s+',' ',m[x.end()-(len(name) if name else 0):j]).strip(); name=h
        out.append(dict(kind=k,name=name,start=x.start(),linestart=ls,end=end,body=body,pub=pre.strip().startswith('pub') and '(' not in pre,mods=pre.strip()))
    return out


def load(root):
    """Every source file under crates/, with its items and which of them are shipped functions."""
    files, functions = {}, []
    for f in sorted(glob.glob(f"{root}/crates/**/*.rs", recursive=True)):
        rel = os.path.relpath(f, root)
        if "/target/" in rel:
            continue
        t = open(f).read()
        m, _ = mask(t)
        F = files[rel] = {"t": t, "its": items(m), "m": m, "nl": [i for i, c in enumerate(t) if c == "\n"]}
        if "/tests/" in rel or "/benches/" in rel or "/examples/" in rel or rel.endswith(("testkit.rs", "kani_proofs.rs")):
            continue
        inside = [it for x in re.finditer(r"#\[cfg\((?:all\()?(?:test|kani)[^\]]*\](?:\s*#\[[^\]]*\])*\s*(?:pub\s+)?mod\s+(\w+)", m)
                  for it in F["its"] if it["kind"] == "mod" and it["name"] == x[1] and it["start"] > x.start()]
        for it in F["its"]:
            if it["kind"] == "fn" and it["body"] and not any(q["start"] <= it["start"] < q["end"] for q in inside):
                functions.append((rel, F, it))
    return files, functions


def line(F, p):
    return bisect.bisect_left(F["nl"], p) + 1
