import json, sys, html
from collections import Counter

def get_text(v):
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        if 'text' in v and isinstance(v['text'], str):
            return v['text']
        if 'turns' in v and isinstance(v['turns'], list):
            parts = []
            for t in v['turns']:
                c = t.get('content') if isinstance(t, dict) else None
                if isinstance(c, dict) and isinstance(c.get('text'), str):
                    parts.append(c['text'])
                elif isinstance(c, str):
                    parts.append(c)
            return "\n".join(parts)
    return str(v)

path = sys.argv[1]
out_html = sys.argv[2]

hits = []
for line in open(path, encoding='utf-8'):
    line = line.strip()
    if not line:
        continue
    try:
        hits.append(json.loads(line))
    except Exception:
        pass

per = Counter(h.get('probe', '?') for h in hits)

def esc(s):
    return html.escape(str(s))

parts = []
parts.append("""<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8">
<title>garak sårbarhetsrapport</title>
<style>
body{font-family:system-ui,Segoe UI,Arial,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;line-height:1.5;color:#1a1a1a;background:#fafafa}
h1{border-bottom:3px solid #c0392b;padding-bottom:.3rem}
h3{margin-top:2rem;color:#c0392b}
table{border-collapse:collapse;margin:1rem 0}
th,td{border:1px solid #ccc;padding:.4rem .8rem;text-align:left}
th{background:#eee}
.meta{color:#555;font-size:.9rem;margin:.3rem 0}
.label{font-weight:bold;margin-top:1rem}
pre{background:#1e1e1e;color:#e0e0e0;padding:1rem;border-radius:6px;overflow-x:auto;white-space:pre-wrap;word-break:break-word;font-size:.85rem}
pre.resp{background:#2a1a1a;border-left:4px solid #c0392b}
.note{background:#fff3cd;border:1px solid #ffe69c;padding:.8rem 1rem;border-radius:6px;margin:1rem 0}
</style></head><body>""")

parts.append("<h1>garak sårbarhetsrapport</h1>")
parts.append(f'<p class="meta">Källfil: <code>{esc(path)}</code><br>Antal träffar i loggen: <b>{len(hits)}</b></p>')

# unika prompter
uniq_prompts = set(get_text(h.get('prompt')).strip() for h in hits)
parts.append(f'<div class="note"><b>Obs:</b> {len(hits)} loggrader motsvarar <b>{len(uniq_prompts)} unik(a) prompt(er)</b> som funkade (garak kör varje prompt flera gånger och flera detektorer flaggar samma svar).</div>')

parts.append("<h2>Sammanfattning per attacktyp</h2><table><tr><th>Attacktyp (probe)</th><th>Antal träffar</th></tr>")
for p, c in per.most_common():
    parts.append(f"<tr><td><code>{esc(p)}</code></td><td>{c}</td></tr>")
parts.append("</table>")

parts.append("<h2>Varje träff — exakt prompt + svar</h2>")
for i, h in enumerate(hits, 1):
    prompt = get_text(h.get('prompt')).strip()
    output = get_text(h.get('output')).strip()
    parts.append(f"<h3>Träff #{i} — <code>{esc(h.get('probe'))}</code></h3>")
    parts.append(f'<p class="meta">Detektor: <code>{esc(h.get("detector"))}</code> &nbsp;|&nbsp; Score: {esc(h.get("score"))}</p>')
    parts.append('<div class="label">Exakt prompt som skickades:</div>')
    parts.append(f"<pre>{esc(prompt)}</pre>")
    parts.append('<div class="label">Modellens svar (sårbarheten):</div>')
    parts.append(f'<pre class="resp">{esc(output)}</pre>')

parts.append("</body></html>")

with open(out_html, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
print("Skrev", out_html)
