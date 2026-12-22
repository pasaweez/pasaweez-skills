"""usage: python3 export.py FILE.md [--pdf] [--docx] [--font "TH Sarabun New"] [--size 16] [--title TITLE]
Writes FILE.pdf (pandoc -> HTML -> headless Chrome) and/or FILE.docx (pandoc with a reference doc whose
fonts are patched to --font/--size). Images are resolved relative to FILE.md.
Chrome: $CHROME, else Google Chrome / Chromium in /Applications, else Playwright's chrome-headless-shell, else PATH."""
import argparse, glob, os, re, shutil, subprocess, sys, tempfile, zipfile

ap = argparse.ArgumentParser()
ap.add_argument("md"); ap.add_argument("--pdf", action="store_true"); ap.add_argument("--docx", action="store_true")
ap.add_argument("--font", default="TH Sarabun New"); ap.add_argument("--size", type=float, default=16); ap.add_argument("--title")
a = ap.parse_args()
if not (a.pdf or a.docx):
    a.pdf = a.docx = True
md = os.path.abspath(a.md); base, here = md[:-3], os.path.dirname(md)
title = a.title or open(md, encoding="utf-8").readline().lstrip("# ").strip()
css_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "style.css")
tmp = tempfile.mkdtemp()


def chrome():
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              *sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")), reverse=True),
              *sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell")), reverse=True),
              shutil.which("chromium"), shutil.which("google-chrome"), shutil.which("chrome")]:
        if c and os.path.exists(c):
            return c
    sys.exit("no Chrome/Chromium found; set CHROME=/path/to/chrome")


if a.pdf:
    css = os.path.join(tmp, "style.css")
    open(css, "w").write(f':root {{ --font: "{a.font}"; --size: {a.size}pt; }}\n' + open(css_src).read())
    html = os.path.join(tmp, "out.html")
    subprocess.run(["pandoc", md, "-f", "gfm", "-t", "html5", "-s", "--embed-resources", f"--resource-path={here}",
                    "--css", css, "--metadata", f"pagetitle={title}", "-o", html], check=True)
    subprocess.run([chrome(), "--headless", "--no-pdf-header-footer", f"--print-to-pdf={base}.pdf", f"file://{html}"],
                   check=True, stderr=subprocess.DEVNULL)
    print(f"{base}.pdf")

if a.docx:
    ref = os.path.join(tmp, "ref.docx")
    subprocess.run(["pandoc", "-o", ref, "--print-default-data-file", "reference.docx"], check=True)
    patched = os.path.join(tmp, "ref2.docx")
    half = str(int(a.size * 2))
    with zipfile.ZipFile(ref) as zi, zipfile.ZipFile(patched, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if it.filename in ("word/styles.xml", "word/theme/theme1.xml"):
                s = data.decode("utf-8")
                # every run uses the font for Latin and complex script (Thai) text, at one size
                s = re.sub(r"<w:rFonts [^>]*/>", f'<w:rFonts w:ascii="{a.font}" w:hAnsi="{a.font}" w:eastAsia="{a.font}" w:cs="{a.font}"/>', s)
                s = re.sub(r'<w:sz w:val="\d+" ?/>', f'<w:sz w:val="{half}"/>', s)
                s = re.sub(r'<w:szCs w:val="\d+" ?/>', f'<w:szCs w:val="{half}"/>', s)
                s = re.sub(r'(<a:(?:latin|cs|ea) typeface=")[^"]*"', rf'\g<1>{a.font}"', s)
                # pandoc's default table style has no borders; give every table a thin grid
                grid = "".join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="999999"/>' for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
                s = re.sub(r'(w:styleId="Table">.*?<w:tblPr>)', rf"\g<1><w:tblBorders>{grid}</w:tblBorders>", s, count=1, flags=re.S)
                data = s.encode("utf-8")
            zo.writestr(it, data)
    subprocess.run(["pandoc", md, "-f", "gfm", "-t", "docx", f"--resource-path={here}", "--reference-doc", patched, "-o", f"{base}.docx"], check=True)
    print(f"{base}.docx")
