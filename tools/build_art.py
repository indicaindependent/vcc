"""Artwork for the VCC hub README. Static SVG and one PNG: no glow, no animation, no gradient or transparency
behind text. Palette: the VCC house colours (field #0B1015, green #4ADE80, gold #F5A524 for catalog numbers,
rose #FB7185 reserved for WITHDRAWN). Every fact on a release card is in RELEASES below, and each one is
checked against that release's own repository before publishing.
Usage: python3 tools/build_art.py docs/assets [path/to/a-release.nfo]"""
import sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SANS = "Segoe UI, Inter, Helvetica Neue, Arial, sans-serif"
MONO = "Consolas, DejaVu Sans Mono, Menlo, monospace"
T = {
 "dark": dict(bg="#0B1015", panel="#0F161D", panel2="#152029", line="#1F2B36", line2="#2B3A48",
              text="#E9EFF5", muted="#9AA9B7", green="#4ADE80", gold="#F5A524", rose="#FB7185", s1="#123322", s2="#1C5236", s3="#2C8A55"),
 "light": dict(bg="#F3F5F8", panel="#FFFFFF", panel2="#F0F3F7", line="#DCE3EA", line2="#C9D3DD",
               text="#121B24", muted="#52606D", green="#15803D", gold="#A15C00", rose="#BE123C", s1="#D7EEDF", s2="#9FD6B2", s3="#4FAF74"),
}
RELEASES = [
    dict(cat="VCC-001", name="vcc-x402", line="Tip. Sign. Settle.",
         what="Pay-per-command micropayments for Discord. One signature, USDC wallet to wallet.",
         status="RELEASED", status_col="green",
         facts=[("version", "v0.1.0 testnet"), ("released", "2026-12-07"), ("licence", "Apache-2.0"), ("runs on", "Discord + Cloudflare Workers")]),
    dict(cat="VCC-002", name="Lanewire", line="Name it. Pair it. Hear it.",
         what="Two-way lanes for your Base44 Superagent. Signed, labelled, no copy-paste after setup.",
         status="RELEASED", status_col="green",
         facts=[("version", "0.3.3"), ("released", "2026-12-12"), ("licence", "Apache-2.0"), ("runs on", "Windows 10/11 + Linux")]),
    dict(cat="VCC-003", name="VCC Badges", line="Earn it. Show it.",
         what="Your Base44 badges on your GitHub profile. Web generator and one-file CLI.",
         status="RELEASED", status_col="green",
         facts=[("version", "2.0.0"), ("released", "2026-12-14"), ("licence", "MIT"), ("runs on", "Browser + Python 3")]),
]
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def txt(x, y, s, size, fill, weight=400, family=SANS, anchor="start", ls=0):
    l = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{l}>{esc(s)}</text>')
def svg(w, h, body, title, c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title><rect width="{w}" height="{h}" rx="16" fill="{c["bg"]}"/>{body}</svg>\n')
def pill(xr, y, s, col, c, big=False):
    f, h = (20, 38) if big else (12, 24)
    w = len(s) * f * 0.72 + f * 2.2
    return (f'<rect x="{xr-w}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c["panel2"]}" stroke="{col}" stroke-width="2"/>'
            + txt(xr - w / 2, y + h * 0.68, s, f, col, 800, MONO, "middle", 1))
def shade(x, y, w, h, c, flip=False):
    """The classic shade strip as solid blocks: light, medium, dark, then full."""
    cols = [c["s1"], c["s2"], c["s3"], c["green"]]
    if flip: cols = cols[::-1]
    step = w / 4
    return "".join(f'<rect x="{x + i*step:.1f}" y="{y}" width="{step+0.5:.1f}" height="{h}" fill="{col}"/>' for i, col in enumerate(cols))

def banner(c):
    b = shade(64, 64, 220, 14, c) + f'<rect x="284" y="64" width="712" height="14" fill="{c["green"]}"/>' + shade(996, 64, 220, 14, c, True)
    b += txt(64, 200, "VCC", 120, c["text"], 800, MONO, ls=10)
    b += txt(400, 150, "OPEN SOURCE . OPEN MINDS", 22, c["green"], 700, MONO, ls=4)
    b += txt(400, 190, "Vibe coding is the new release scene.", 26, c["text"], 600)
    b += txt(400, 224, "Ship it. Fix it. Ship it again.", 19, c["muted"], 400)
    b += shade(64, 252, 220, 14, c) + f'<rect x="284" y="252" width="712" height="14" fill="{c["green"]}"/>' + shade(996, 252, 220, 14, c, True)
    b += txt(64, 318, "VCC-001", 15, c["gold"], 800, MONO, ls=2) + txt(150, 318, "vcc-x402", 15, c["text"], 600, MONO)
    b += txt(310, 318, "VCC-002", 15, c["gold"], 800, MONO, ls=2) + txt(396, 318, "Lanewire", 15, c["text"], 600, MONO)
    b += txt(540, 318, "VCC-003", 15, c["gold"], 800, MONO, ls=2) + txt(626, 318, "VCC Badges", 15, c["text"], 600, MONO)
    b += txt(1216, 318, "VCC ON DISCORD  .  THE VCC STANDARD v1  .  CC BY 4.0", 14, c["muted"], 700, MONO, "end", 1.5)
    return svg(1280, 356, b, "VCC. Open source, open minds. Vibe coding is the new release scene. Ship it. Fix it. Ship it again.", c)

def releases(c):
    """Sized for phones too: the smallest text here is still about 7 px on a 360 px screen."""
    b = txt(40, 56, "THE RELEASES", 20, c["green"], 700, MONO, ls=3)
    y = 84
    for r in RELEASES:
        col = c[r["status_col"]]
        b += f'<rect x="40" y="{y}" width="1200" height="300" rx="16" fill="{c["panel"]}" stroke="{c["line2"]}" stroke-width="2"/>'
        b += f'<rect x="40" y="{y}" width="12" height="300" rx="5" fill="{c["gold"]}"/>'
        b += txt(80, y + 64, r["cat"], 34, c["gold"], 800, MONO, ls=3)
        b += txt(300, y + 64, r["name"], 46, c["text"], 800)
        b += pill(1212, y + 34, r["status"], col, c, big=True)
        b += txt(80, y + 118, r["line"], 32, c["green"], 700)
        b += txt(80, y + 160, r["what"].split(". ")[0] + ".", 24, c["muted"])
        for i, (k, v) in enumerate(r["facts"][:3]):
            x = 80 + i * 380
            b += f'<rect x="{x}" y="{y+190}" width="360" height="82" rx="10" fill="{c["panel2"]}" stroke="{c["line"]}"/>'
            b += txt(x + 18, y + 220, k.upper(), 16, c["muted"], 800, MONO, ls=1.5)
            b += txt(x + 18, y + 254, v, 24, c["text"], 700)
        y += 324
    return svg(1280, y + 12, b, "The releases: VCC-001 vcc-x402, released v0.1.0 testnet 2026-12-07; VCC-002 Lanewire, released 0.3.3 2026-12-12; VCC-003 VCC Badges, released 2.0.0 2026-12-14", c)

def trust(c):
    steps = [("SOURCE", "The exact tag and commit,", "licence and notices."),
             ("BUILD", "Toolchain and pinned", "dependencies, written down."),
             ("CLAIMS", "Shipped vs planned,", "evidence for every line."),
             ("NFO", "CP437 bytes, 80 columns,", "plus a plain-text twin."),
             ("CHECKSUMS", "Full SHA-256 for every", "file people download."),
             ("BOARD", "Listed with a date.", "Corrections stay visible.")]
    b = txt(40, 52, "HOW A RELEASE EARNS TRUST", 20, c["green"], 700, MONO, ls=3)
    w, h = 384, 140
    for i, (head, l1, l2) in enumerate(steps):
        row, col = divmod(i, 3); x, y = 40 + col * (w + 24), 78 + row * (h + 24)
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c["panel"]}" stroke="{c["line2"]}" stroke-width="1.5"/>'
        b += f'<circle cx="{x+36}" cy="{y+38}" r="17" fill="{c["green"]}"/>' + txt(x + 36, y + 44, str(i + 1), 16, c["bg"], 800, SANS, "middle")
        b += txt(x + 66, y + 46, head, 24, c["text"], 800, MONO, ls=2)
        b += txt(x + 24, y + 86, l1, 21, c["muted"]) + txt(x + 24, y + 114, l2, 21, c["muted"])
    return svg(1280, 78 + 2 * (h + 24) + 18, b, "How a release earns trust: source, build, claims, NFO, checksums, board", c)

def promises(c):
    p = ["Show the source", "Give people something to check", "Explain the build", "Tell the truth about the result",
         "Respect the machine", "Keep private things private", "Build for consenting users", "Make it readable and reportable",
         "Credit the work", "Own the second release"]
    b = txt(40, 52, "THE VCC STANDARD  .  TEN PROMISES", 20, c["green"], 700, MONO, ls=3)
    for i, s in enumerate(p):
        col, row = divmod(i, 5); x, y = 40 + col * 610, 76 + row * 64
        b += f'<rect x="{x}" y="{y}" width="590" height="54" rx="10" fill="{c["panel"]}" stroke="{c["line"]}"/>'
        b += txt(x + 20, y + 36, f"{i+1:02d}", 22, c["gold"], 800, MONO) + txt(x + 76, y + 36, s, 23, c["text"], 600)
    return svg(1280, 76 + 5 * 64 + 14, b, "The VCC Standard, ten promises: " + "; ".join(p), c)

def nfo_png(nfo_path, out_png):
    from PIL import Image, ImageDraw, ImageFont
    lines = Path(nfo_path).read_bytes().decode("cp437").replace("\r\n", "\n").rstrip("\n").split("\n")
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 26)
    cw = font.getlength("M"); asc, desc = font.getmetrics(); lh = asc + desc
    W = int(cw * 80 + 96); H = lh * len(lines) + 96
    im = Image.new("RGB", (W, H), "#0B1015"); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text((48, 48 + i * lh), l, font=font, fill="#D7E0E8")
    im.save(out_png, optimize=True)
    return W, H, len(lines)

for theme, c in T.items():
    for name, fn in (("banner", banner), ("releases", releases), ("trust", trust), ("promises", promises)):
        (OUT / f"{name}-{theme}.svg").write_text(fn(c))
if len(sys.argv) > 2:
    print("nfo preview", nfo_png(sys.argv[2], OUT / "nfo-preview.png"))
print("wrote", len(list(OUT.glob("*.svg"))), "svg files to", OUT)
