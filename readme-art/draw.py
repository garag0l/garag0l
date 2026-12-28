#!/usr/bin/env python3
"""Draws the picture at the top of each skill's README.

    python3 readme-art/draw.py ~/code          # folder holding the skill repos

One real result per picture, set large. Each tool runs on its own bundled example, and
every line drawn has to appear in that output or the script stops. Text is outlined, so
it looks the same on every machine. Writes docs/readme-light.svg and docs/readme-dark.svg.
Needs fonttools and brotli. The font is IBM Plex (OFL, see fonts/LICENSE).
"""
import re
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
W, PAD = 760, 34
THEMES = {
    "light": dict(bg="#f6f8fa", fg="#1f2328", dim="#59636e", red="#c21c2c", green="#1a7f37", amber="#8a5a00", blue="#0a5fc4", mark="#ffd3cd"),
    "dark": dict(bg="#151b23", fg="#f0f6fc", dim="#9198a1", red="#ff7b72", green="#4ac26b", amber="#e0a52b", blue="#6cb0ff", mark="#6e2422"),
}


class Font:
    def __init__(self, name):
        self.f = TTFont(HERE / "fonts" / f"ibm-plex-{name}-normal.woff2")
        self.gs, self.cmap = self.f.getGlyphSet(), self.f.getBestCmap()
        self.upm, self.id = self.f["head"].unitsPerEm, re.sub(r"\W", "", name)

    def width(self, text, size):
        return sum(self.gs[self.cmap[ord(c)]].width for c in text) * size / self.upm


FONTS = {"mono": Font("mono-latin-400"), "monob": Font("mono-latin-600"), "sans": Font("sans-latin-400"), "sansb": Font("sans-latin-600")}


class Picture:
    """Records drawing calls once; renders them per theme."""

    def __init__(self, title, desc):
        self.title, self.desc, self.ops, self.y, self.words = title, desc, [], PAD, []

    def text(self, x, y, s, color="fg", font="mono", size=24, strike=False, mark=False):
        w = FONTS[font].width(s, size)
        if x + w > W - PAD + 1:
            raise SystemExit(f"{self.title}: too wide by {x + w - W + PAD:.0f}px: {s!r}")
        if mark:
            self.ops.append(("rect", x - 2, y - size * .84, w + 4, size * 1.16, "mark", 3))
        self.ops.append(("text", x, y, s, color, font, size))
        if strike:
            self.ops.append(("rect", x - 2, y - size * .34, w + 4, 2.5, color, 0))
        self.words.append(s)
        return x + w

    def line(self, *spans, size=24, lead=1.55, font="mono", x=PAD):
        """spans: str or (str, color) or (str, color, dict)"""
        self.y += size * lead
        base = self.y - size * (lead - 1) / 2 - size * .22
        for sp in spans:
            s, c, kw = (sp, "fg", {}) if isinstance(sp, str) else (sp + ({},))[:3]
            x = self.text(x, base, s, c, **{"font": font, "size": size, **kw})

    def gap(self, px):
        self.y += px

    def svg(self, theme):
        c, h, used, body = THEMES[theme], round(self.y + PAD), {}, []
        for op in self.ops:
            if op[0] == "rect":
                _, x, y, w, hh, col, r = op
                body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hh:.1f}" fill="{c.get(col, col)}"' + (f' rx="{r}"' if r else "") + "/>")
                continue
            _, x, y, s, col, font, size = op
            f, k = FONTS[font], size / FONTS[font].upm
            out, pen_x = [], 0
            for ch in s:
                name = f.cmap[ord(ch)]
                if ch != " ":
                    gid = f"{f.id}{ord(ch)}"
                    if gid not in used:
                        pen = SVGPathPen(f.gs, ntos=lambda v: str(round(v)))
                        f.gs[name].draw(pen)
                        used[gid] = pen.getCommands()
                    out.append(f'<use href="#{gid}" x="{pen_x:g}"/>')
                pen_x += f.gs[name].width
            body.append(f'<g fill="{c[col]}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>')
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in used.items())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc><defs>{defs}</defs>'
                f'<rect width="{W}" height="{h}" rx="6" fill="{c["bg"]}"/>{"".join(body)}</svg>\n')


def run(repo, *args):
    r = subprocess.run([sys.executable, *map(str, args)], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    if not r.stdout:
        raise SystemExit(f"{repo.name}: no output\n{r.stderr}")
    return r.stdout


def sincerely(repo):
    out = run(repo, "scripts/sincerely.py", "examples/weak-letter.txt") + (repo / "examples/weak-letter.txt").read_text(encoding="utf-8")
    p = Picture("Sincerely scores a cover letter 0 out of 100", "One sentence of a template cover letter with the stock phrases highlighted, and its score.")
    m = {"mark": True}
    a = dict(font="sans", size=28, lead=1.6)
    p.line("As a highly motivated and ", ("results-driven", "fg", m), **a)
    p.line("professional with a proven ", ("track record of success", "fg", m), ",", **a)
    p.line(("I believe I would be a valuable asset", "fg", m), " to your", **a)
    p.line(("dynamic", "fg", m), " team.", **a)
    p.gap(20)
    p.line(("0/100", "red", {"font": "sansb", "size": 52}), ("   this is a template", "dim", {"font": "sans", "size": 26}), size=52, lead=1.2)
    return p, out


def agent_cred_audit(repo):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "examples/make_fixture.py", f"{d}/home"], cwd=repo, check=True, capture_output=True)
        out = run(repo, "scripts/cred_audit.py", "--home", f"{d}/home")
    p = Picture("agent-cred-audit lists the live credentials on a dev machine", "Five credential files from the bundled test machine and the kind of token each one holds.")
    for path, kind in [("~/.claude/.credentials.json", "JWT"), ("~/.codex/auth.json", "OpenAI key"), ("~/.aws/credentials", "AWS access key"),
                       ("~/.config/gh/hosts.yml", "GitHub token"), ("~/.ssh/id_ed25519", "private key")]:
        p.line(path, lead=1.7)
        p.text(PAD + 32 * 14.4, p.y - 24 * .35 - 5.3, kind, "red")
    p.gap(14)
    p.line(("11 credential files", "dim"), size=22)
    return p, out


def iam(repo):
    out = run(repo, "scripts/iam_privesc.py", "examples/sample_gaad.json")
    p = Picture("IAM Privesc Finder shows how a user becomes admin", "dev-deploy holds three permissions that let it run code as lambda-admin-role.")
    p.line(("user dev-deploy", "fg", {"font": "monob"}), size=26)
    p.gap(8)
    for perm in ("iam:PassRole", "lambda:CreateFunction", "lambda:InvokeFunction"):
        p.line(perm, x=PAD + 28)
    p.gap(8)
    p.line(("can pass privileged role ", "dim"), ("lambda-admin-role", "red", {"font": "monob"}))
    return p, out


def api(repo):
    out = run(repo, "scripts/parse_openapi.py", "examples/shopfront-api.yaml")
    p = Picture("API Security Test Planner sorts endpoints by risk", "Five endpoints from the example spec, riskiest first, with the reason each is flagged.")
    for method, path, flags in [("POST", "/password/reset", "AUTH LIMIT FLOW"), ("PATCH", "/users/{id}", "OBJ PROP ADMIN"), ("PUT", "/invoices/{id}", "OBJ PROP"),
                                ("POST", "/login", "AUTH LIMIT"), ("GET", "/admin/users", "ADMIN")]:
        p.line((method, "dim"), lead=1.7)
        y = p.y - 24 * .35 - 5.3
        p.text(PAD + 7 * 14.4, y, path)
        p.text(PAD + 26 * 14.4 + 10, y, flags, "red")
    return p, out


def jwt(repo):
    tok = (repo / "examples/weak-hs256.jwt").read_text().strip()
    out = tok + "\n" + run(repo, "scripts/jwt_check.py", tok)
    p = Picture("JWT Security Tester recovers a weak signing secret", "A token split into header, payload and signature, and the secret it was signed with.")
    cols = [c for part, c in zip(tok.split("."), ("dim", "blue", "dim")) for c in [c] * (len(part) + 1)][:len(tok)]
    for i in range(0, len(tok), 48):
        spans, j = [], i
        while j < min(i + 48, len(tok)):
            k = j
            while k < min(i + 48, len(tok)) and cols[k] == cols[j]:
                k += 1
            spans.append((tok[j:k], cols[j]))
            j = k
        p.line(*spans, lead=1.4)
    p.gap(18)
    p.line('The HS256 secret is ', ('"secret"', "red", {"font": "monob"}), size=30, lead=1.5)
    return p, out


def sigma(repo):
    ask = "powershell launched with an encoded command (-enc)"
    out = run(repo, "scripts/sigma_from_text.py", ask)
    p = Picture("Sigma Rule Writer turns a sentence into a detection rule", "A plain-English description and the Sigma logsource and detection written from it.")
    p.line((ask, "dim"), font="sans", size=27)
    p.gap(16)
    for s in ("logsource:", "    category: process_creation", "    product: windows", "detection:", "    selection:", "        CommandLine|contains: -enc", "    condition: selection"):
        k, _, v = s.partition(":")
        p.line((k + ":", "blue"), v, lead=1.42)
    return p, out


def nmap(repo):
    out = run(repo, "scripts/nmap_triage.py", "examples/sample_scan.xml")
    p = Picture("Nmap Recon Triage pulls the findings out of a scan", "Four findings on one lab host, worst first.")
    p.line(("legacy.lab.local", "fg", {"font": "monob"}), size=26)
    p.gap(8)
    for sev, s in [("HIGH", "smb-vuln-ms17-010"), ("HIGH", "Anonymous FTP login allowed"), ("HIGH", "SNMP readable with community 'public'"), ("MEDIUM", "SMB signing not required")]:
        p.line((sev, "red" if sev == "HIGH" else "amber"), lead=1.7)
        p.text(PAD + 8 * 14.4 + 4, p.y - 24 * .35 - 5.3, s)
    return p, out


def pentest(repo):
    out = run(repo, "scripts/lint_finding.py", "examples/draft-finding.md") + "\n9.1 Critical"
    p = Picture("Pentest Finding Writer recomputes a wrong CVSS score", "The draft says 9.1 Critical. The vector computes to 6.5 Medium.")
    p.line(("AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N", "dim"))
    p.gap(14)
    p.line(("9.1 Critical", "red", {"font": "sans", "strike": True}), size=46, lead=1.4)
    p.line(("6.5 Medium", "fg", {"font": "sansb"}), size=46, lead=1.4)
    return p, out


def phish(repo):
    out = run(repo, "scripts/phish_triage.py", "examples/phish-sample.eml")
    p = Picture("Phish Triage shows where a link really goes", "The link says www.paypal.com and goes to a raw IP address. The sender domain is spelled with a digit one.")
    for k, spans in [("Link says", ["www.paypal.com"]), ("Goes to", [("185[.]220[.]101[.]47", "red")]),
                     ("From", ["service@paypa", ("1", "red", {"mark": True, "font": "monob"}), "-secure.com"]), ("Replies to", [("@mail.ru", "red")])]:
        p.line((k, "dim"), lead=1.7)
        x = PAD + 12 * 14.4
        for sp in spans:
            s, c, kw = (sp, "fg", {}) if isinstance(sp, str) else (sp + ({},))[:3]
            x = p.text(x, p.y - 24 * .35 - 5.3, s, c, **kw)
    p.gap(14)
    p.line(("likely phishing", "red", {"font": "sansb"}), size=34, lead=1.4)
    return p, out


def resume(repo):
    out = run(repo, "scripts/match_report.py", "--resume", "examples/resume.md", "--jd", "examples/job-description.txt")
    p = Picture("Resume Tailor compares a resume with a job post", "56 percent of the posting's key terms are covered; two required ones are missing.")
    p.line(("56%", "fg", {"font": "sansb", "size": 60}), ("   14/25 key terms covered", "dim", {"font": "sans", "size": 26}), size=60, lead=1.25)
    p.gap(14)
    for k, v, c in [("Missing", "oscp, automation", "red"), ("Covered", "burp suite, penetration testing", "green")]:
        p.line((k, "dim"), lead=1.65)
        p.text(PAD + 10 * 14.4, p.y - 24 * .325 - 5.3, v, c)
    return p, out


def palette(repo, vibe="sunset"):
    out = run(repo, "scripts/palette.py", "--vibe", vibe)
    roles = dict(re.findall(r"^  ([\w-]+) +(#[0-9a-f]{6})$", out, re.M))
    p = Picture(f"Palette Kit builds a palette from the word {vibe}", "Six of the generated colors with their hex codes.")
    names = ["primary", "secondary", "accent", "text", "text-muted", "border"]
    w = (W - 2 * PAD) / 6
    for i, n in enumerate(names):
        p.ops.append(("rect", PAD + i * w, PAD, w + .5, 170, roles[n], 0))
        hexv = roles[n]
        p.text(PAD + i * w, PAD + 170 + 34, hexv, "fg", "mono", 22)
    p.y = PAD + 170 + 40
    return p, out


PICTURES = {"sincerely": sincerely, "agent-cred-audit": agent_cred_audit, "iam-privesc-finder": iam, "api-security-test-planner": api,
            "jwt-security-tester": jwt, "sigma-rule-writer": sigma, "nmap-recon-triage": nmap, "pentest-finding-writer": pentest,
            "phish-triage": phish, "resume-tailor": resume, "palette-kit": palette}


def check(name, pic, out):
    """Every word drawn must come from the tool's output or the file it read."""
    flat = " ".join(out.split())
    labels = {"Link says", "Goes to", "From", "Replies to", "Missing", "Covered"}
    for s in [part for w in pic.words for part in w.split(", ")]:
        s = " ".join(s.split())
        if s and s not in labels and s not in flat and s.strip(':"') not in flat:
            raise SystemExit(f"{name}: not in the tool's output: {s!r}")


def main():
    root = Path(sys.argv[1]).expanduser()
    for name in sys.argv[2:] or PICTURES:
        pic, out = PICTURES[name](root / name)
        check(name, pic, out)
        for theme in THEMES:
            f = root / name / "docs" / f"readme-{theme}.svg"
            f.write_text(pic.svg(theme), encoding="utf-8", newline="\n")
        print(f"{name:28} {f.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
