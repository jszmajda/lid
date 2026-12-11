"""Rebuild the three xseg arm branches from the original session's transcript, outside /tmp so a reboot can't wipe them."""
import hashlib, json, re, subprocess, sys
from pathlib import Path

transcript, lid_repo, dest = sys.argv[1], sys.argv[2], Path(sys.argv[3])
S = "plugins/linked-intent-dev/skills/linked-intent-dev/SKILL.md"
WANT = {  # SKILL.md hashes from the cfg volumes the finished forks' arms left behind
    "xseg-c": "dbad9c8f61c2446b61aeedfb407ef1805e62f995967eec0b2f6372607ce62f94",
    "xseg-cplus": "b302b4b130fac32afbc5cee15adbbe16b8facda57c5449c31fab543143bbaae8",
    "xseg-d": "21d7dc6e6d9999e11aaf12d783eab82cc9e04ae1b1ab1c67d35fc44c268ec825",
}
cmds = {}
for line in open(transcript):
    if not line.strip():
        continue
    r = json.loads(line)
    c = r.get("message", {}).get("content", "") if r.get("type") == "assistant" else ""
    if isinstance(c, list):
        for b in c:
            if b.get("type") == "tool_use":
                cmds[b["id"]] = b["input"].get("command", "")
full = re.search(r"cat > /tmp/lse/gen/insert\.md <<'EOF'\n(.*?\n)EOF\n", cmds["toolu_01V3V7zxwCPAw81Vw2bNhPNC"], re.S).group(1)

anchor = "**Across segment boundaries, pause.**"
SENT = " A boundary limits where you edit without asking, never where you look."
REPORT = " When you conclude a change stays inside its segment, say where you looked; never report a bare \"nothing found\"."
D_SENT = (" Whether a change crosses a boundary is established by searching for what relies on it "
          "(see *Decisions other nodes rely on*), never assumed from where the change starts.")

def git(*a):
    subprocess.run(["git", "-C", str(dest), *a], check=True)

subprocess.run(["git", "clone", "-q", "--no-hardlinks", lid_repo, str(dest)], check=True)
ok = True
for branch, extra, insert in (("xseg-c", SENT, None), ("xseg-cplus", SENT + REPORT, None), ("xseg-d", D_SENT, full)):
    git("checkout", "-q", "-B", branch, "v1.4.6")
    s = (dest / S).read_text()
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + extra)
    if insert:
        i = s.index("\n## Bug fixes")
        s = s[:i] + "\n" + insert + s[i + 1:]
    (dest / S).write_text(s)
    git("-c", "user.email=e@x", "-c", "user.name=eval", "commit", "-qam", f"eval arm {branch}")
    got = hashlib.sha256(s.encode()).hexdigest()
    match = got == WANT[branch]
    ok &= match
    print(branch, "MATCH" if match else f"MISMATCH {got}")
sys.exit(0 if ok else 1)
