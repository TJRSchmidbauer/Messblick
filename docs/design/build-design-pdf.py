#!/usr/bin/env python3
"""Baut aus docs/anleitung-lehrkraefte.md die gestaltete PDF-Fassung (Markenhandbuch-Layout im Messblick-Look).

Aufruf (im Repo-Wurzelordner):  python3 docs/design/build-design-pdf.py
Voraussetzungen: pandoc, poppler (pdfinfo, pdftotext), Node mit playwright (Chromium), npm install (Schriften aus @fontsource).
Ausgabe: docs/anleitung-lehrkraefte-design.pdf (und docs/design/anleitung-lehrkraefte-design.html als Quelle).
"""
import base64, re, subprocess, pathlib, html, sys, json

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / 'docs'
NM = ROOT / 'node_modules'
OUT_HTML = DOCS / 'design/anleitung-lehrkraefte-design.html'
OUT_PDF = DOCS / 'anleitung-lehrkraefte-design.pdf'

def b64(p): return base64.b64encode(p.read_bytes()).decode()

md = (DOCS / 'anleitung-lehrkraefte.md').read_text(encoding='utf-8')
body_md = md.split('\n---\n', 1)[1]
body_md = re.sub(r'\n---\n\n\*Messblick ist von.*?\*\n', '\n', body_md, flags=re.S)
frag = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none'], input=body_md,
                      capture_output=True, text=True, check=True).stdout

frag = frag.replace('src="../public/', f'src="file://{ROOT}/public/')
frag = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)" ?/?></p>',
              lambda m: f'<figure><img src="{m[1]}" alt=""><figcaption>{m[2]}</figcaption></figure>', frag)

def box(m):
    inner = m[1]
    head = re.search(r'<strong>([^<]*)</strong>', inner)
    h = (head[1] if head else '').lower()
    kind = 'merke' if re.search(r'wichtig|stand: noch nicht', h) else 'hinweis'
    return f'<aside class="{kind}">{inner}</aside>'
frag = re.sub(r'<blockquote>(.*?)</blockquote>', box, frag, flags=re.S)
frag = frag.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')

parts = re.split(r'(?=<h2 id=)', frag)
chapters = []
for p in parts[1:]:
    m = re.match(r'<h2 id="([^"]*)">(.*?)</h2>', p, flags=re.S)
    cid, title = m[1], re.sub(r'<[^>]+>', '', m[2])
    rest = p[m.end():]
    subs = [re.sub(r'<[^>]+>', '', s) for s in re.findall(r'<h3 id="[^"]*">(.*?)</h3>', rest, flags=re.S)]
    chapters.append(dict(id=cid, title=title, rest=rest, subs=subs))

for c in chapters:
    mm = re.match(r'^(\d+)\s+(.*)$', c['title'])
    if mm: c['num'], c['name'], c['kind'] = mm[1], mm[2], 'kap'
    else:
        ma = re.match(r'^Anhang ([A-D]):\s*(.*)$', c['title'])
        c['num'], c['name'], c['kind'] = (ma[1], ma[2], 'anh') if ma else ('', c['title'], 'kap')

LEDE = {
 '1': 'Was Messblick leistet, wo seine Grenzen liegen und warum die Kamera genügt.',
 '2': 'In zwei Minuten von der Adresse zur ersten Messkurve, ganz ohne Gerät.',
 '3': 'Quelle, Geräte, Messen, Auswertung: die Register der App.',
 '4': 'Fünf Regeln für ein gutes Bild: ruhig, frontal, groß, gleichmäßig.',
 '5': 'Zeiger, Ziffern, Marker, Lichtschranke, Mikrofon, Fit: jeder Schritt der Bedienung.',
 '6': 'Neunzehn Standardversuche mit Ablauf, Ergebnis und Literaturvergleich.',
 '7': 'Lehrerversuch, Gruppenarbeit, Aufgabe für die Klasse, Klassenansicht.',
 '8': 'CSV, XLSX, Graph und Protokoll für Heft, Mappe und Tabellenkalkulation.',
 '9': 'Beamer, Handy, Hoher Kontrast und ein Graph, den man hören kann.',
 '10': 'Kondensator, Fadenpendel, Videoauswertung als Routinen zum Erproben.',
 '11': 'Wenn die Zahl nicht stimmt, die Kamera nicht startet oder der Fit nicht trägt.',
 '12': 'Keine Konten, keine Fremdserver, Daten nur im Browser.',
 '13': 'Was angenommen wurde, was fehlt und was noch geprüft werden muss.',
 'A': 'Alle Vorlagen mit Kennung, Art, Themenbereich und gesuchter Größe.',
 'B': 'Vor dem ersten Einsatz, vor und nach jeder Stunde abhaken.',
 'C': 'Messraten, Tasten, Fitmodelle und Fehlerarten auf einer Seite.',
 'D': 'Betrieb, Datenschutz und Technik für Kollegium und Schul-IT.',
}

toc, chap_html = [], []
for c in chapters:
    lab = c['num']
    prefix = f'Kapitel {lab}' if c['kind'] == 'kap' else f'Anhang {lab}'
    toc.append((prefix, c['name'], c['id']))
    subs = ''.join(f'<li>{html.escape(s)}</li>' for s in c['subs'][:9])
    opener = (f'<section class="opener {c["kind"]}" id="{c["id"]}"><div class="o-top">{prefix}</div>'
              f'<div class="o-num">{lab}</div><h2>{html.escape(c["name"])}</h2>'
              f'<p class="o-lede">{html.escape(LEDE.get(lab, ""))}</p>'
              + (f'<ul class="o-subs">{subs}</ul>' if subs else '') + '</section>')
    chap_html.append(opener + f'<section class="chapter">{c["rest"]}</section>')

pf = pathlib.Path(__file__).parent / 'pages.json'
PAGES = json.loads(pf.read_text()) if pf.exists() else {}
toc_html = '<ol class="toc">' + ''.join(
    f'<li><a href="#{i}"><span class="tk">{k}</span><span class="tt">{html.escape(t)}</span><span class="tp">{PAGES.get(i, "")}</span></a></li>' for k, t, i in toc) + '</ol>'

def ff(family, weight, files):
    return ''.join(f'@font-face{{font-family:"{family}";font-weight:{weight};{ur}src:url(data:font/woff2;base64,{b64(p)}) format("woff2")}}\n' for p, ur in files)
ext = 'unicode-range:U+0100-02AF,U+1E00-1EFF,U+20A0-20CF;'
AH, SG, JB = NM / '@fontsource/atkinson-hyperlegible/files', NM / '@fontsource/space-grotesk/files', NM / '@fontsource-variable/jetbrains-mono/files'
font_faces = (
    ff('Atkinson', 400, [(AH / 'atkinson-hyperlegible-latin-400-normal.woff2', ''), (AH / 'atkinson-hyperlegible-latin-ext-400-normal.woff2', ext)]) +
    ff('Atkinson', 700, [(AH / 'atkinson-hyperlegible-latin-700-normal.woff2', ''), (AH / 'atkinson-hyperlegible-latin-ext-700-normal.woff2', ext)]) +
    ff('Space Grotesk', 500, [(SG / 'space-grotesk-latin-500-normal.woff2', ''), (SG / 'space-grotesk-latin-ext-500-normal.woff2', ext)]) +
    ff('Space Grotesk', 700, [(SG / 'space-grotesk-latin-700-normal.woff2', ''), (SG / 'space-grotesk-latin-ext-700-normal.woff2', ext)]) +
    ff('JetBrains Mono', '100 800', [(JB / 'jetbrains-mono-latin-wght-normal.woff2', ''), (JB / 'jetbrains-mono-latin-ext-wght-normal.woff2', ext)]))

css = (pathlib.Path(__file__).parent / 'design.css').read_text(encoding='utf-8')

legend = ('<div class="legend"><b>Zeichen</b><span><i></i> Merke, Stand</span><span>☞ Hinweis, Tipp, Stolperstein</span>'
          '<span>☐ Checkliste</span><span><code>Mono</code> Tasten, Adressen, Kennungen</span></div>')

doc = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Messblick – Handreichung für Lehrkräfte</title>
<style>{font_faces}{css}</style></head><body>
<section class="cover"><div class="c-shell"><div class="c-mark">ts<span class="dot">.</span><span class="nm">Messblick</span></div>
<div class="c-tabs"><span><b>1</b>Quelle</span><span><b>2</b>Geräte</span><span><b>3</b>Messen</span><span class="act"><b>4</b>Auswertung</span></div></div>
<div class="c-body"><div class="c-kicker">Messblick · Physik-Messwerterfassung</div>
<h1>Hand&shy;reichung für Lehr&shy;kräfte</h1>
<p class="c-sub">Messgeräte im Physikunterricht abfilmen, Werte ablesen, Graph, Fit und Protokoll erhalten: Bedienung, Einsatz, Technik.</p>
<div class="c-cards"><div class="c-card k1"><div class="cn">● Gerät 1</div><div class="cv">2,82<small>V</small></div><div class="ok">✓ sicher gelesen</div></div>
<div class="c-card k2"><div class="cn">▲ Gerät 2</div><div class="cv">0,66<small>A</small></div><div class="ok">✓ sicher gelesen</div></div></div>
<div class="c-note">Beispielwerte der Demo-Quelle</div></div>
<div class="c-meta"><div><b>Stand</b>13.12.2026</div><div><b>Fassung</b>1.0 für die Fachschaft</div><div><b>Zu</b>Messblick 2.0</div></div>
<div class="c-bar"><i style="background:#FBF4EC"></i><i style="background:#FAD2B8"></i><i style="background:#F6B48F"></i><i style="background:#2E2A28"></i></div></section>
<section class="front"><h2 class="toch">Inhalt</h2>{toc_html}
<aside class="hinweis"><strong>Wie diese Handreichung zu lesen ist.</strong> Sie beschreibt, was Messblick kann und wie sich das im Unterricht nutzen lässt. Die Unterrichtsvorschläge sind noch nicht in der Klasse erprobt, und Messblick wurde noch nicht an echten Geräten im Unterricht getestet. Eilige lesen Kapitel 2 und Anhang B, die Schul-IT Anhang D.</aside>
{legend}</section>
{''.join(chap_html)}
<section class="back"><p>Messblick von Tobias Schmidbauer (schmidbauer.io), Lizenz CC BY-NC 4.0 (Namensnennung, nicht kommerziell). Gestaltung nach dem Corporate Design von schmidbauer.io. Schriften: Space Grotesk, Atkinson Hyperlegible und JetBrains Mono (SIL Open Font License 1.1). Alle Abbildungen zeigen die eingebaute Demo, kein echtes Experiment. Diese Handreichung wurde KI-gestützt erstellt.</p></section>
</body></html>'''
OUT_HTML.write_text(doc, encoding='utf-8')

js = f'''
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch(process.env.CHROMIUM_PATH?{{executablePath:process.env.CHROMIUM_PATH}}:{{}});const p=await b.newPage();
await p.goto('file://{OUT_HTML}');await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{OUT_PDF}',format:'A4',preferCSSPageSize:true,printBackground:true}});await b.close()}})();
'''
subprocess.run(['node', '-e', js], check=True, cwd=ROOT)
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(OUT_PDF)], capture_output=True, text=True).stdout)[1])
found = {}
for pg in range(1, n + 1):
    t = subprocess.run(['pdftotext', '-f', str(pg), '-l', str(pg), str(OUT_PDF), '-'], capture_output=True, text=True).stdout
    lines = [l.strip() for l in t.splitlines()]
    for k, tt, i in toc:
        if k.upper() in lines and i not in found and 'Inhalt' not in lines[:2]: found[i] = pg
changed = (not pf.exists()) or json.loads(pf.read_text()) != found
pf.write_text(json.dumps(found))
if changed and '--second' not in sys.argv:
    subprocess.run([sys.executable, __file__, '--second'], check=True)
print('ok', OUT_PDF, n, 'Seiten')
