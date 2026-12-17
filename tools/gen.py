import json, html, pathlib

LEADS = json.load(open(pathlib.Path(__file__).parent / "leads.json", encoding="utf-8"))
OUT = pathlib.Path(__file__).resolve().parent.parent / "previews"

TPL = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} – {city}</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Georgia,'Times New Roman',serif;color:#2b2320;background:#fbf7f4}}
.hero{{min-height:520px;padding:48px 24px;display:flex;flex-direction:column;justify-content:flex-end;
 background:linear-gradient(160deg,{c1} 0%,{c2} 100%);color:#fff;position:relative;overflow:hidden}}
.hero:before{{content:"";position:absolute;width:420px;height:420px;border-radius:50%;
 background:rgba(255,255,255,.12);top:-120px;right:-140px}}
.tag{{font:600 12px/1 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.9}}
h1{{font-size:44px;line-height:1.05;margin:14px 0 10px;font-weight:400}}
.sub{{font:16px/1.5 system-ui,sans-serif;opacity:.95;max-width:520px}}
.rating{{display:inline-block;margin-top:18px;background:rgba(255,255,255,.18);padding:8px 14px;
 border-radius:30px;font:600 14px system-ui,sans-serif}}
.btn{{display:block;margin-top:22px;background:#fff;color:{c2};text-align:center;padding:16px;
 border-radius:14px;font:700 16px system-ui,sans-serif;text-decoration:none;max-width:420px}}
section{{padding:40px 24px;max-width:760px;margin:auto}}
h2{{font-size:28px;font-weight:400;margin-bottom:18px}}
.row{{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid #eadfd8;
 font:15px/1.4 system-ui,sans-serif}}
.row b{{white-space:nowrap;color:{c2}}}
.gal{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.gal div{{aspect-ratio:1;border-radius:14px;background:linear-gradient(135deg,{c1}55,{c2}88);
 display:flex;align-items:center;justify-content:center;color:#fff;font:13px system-ui,sans-serif}}
.why{{display:grid;gap:12px;font:15px/1.5 system-ui,sans-serif}}
.why div{{background:#fff;border-radius:14px;padding:16px;border:1px solid #eadfd8}}
.contact{{font:15px/1.7 system-ui,sans-serif}}
footer{{text-align:center;padding:28px;font:12px system-ui,sans-serif;color:#9a8a82}}
</style></head><body>
<div class="hero">
 <div class="tag">{niche} · {district}</div>
 <h1>{name}</h1>
 <div class="sub">{tagline}</div>
 <div class="rating">★ {rating} · {reviews} Bewertungen</div>
 <a class="btn" href="#">Termin online buchen</a>
</div>
<section><h2>Leistungen &amp; Preise</h2>{services}</section>
<section><h2>Arbeiten</h2><div class="gal">
 <div>Ihr Foto</div><div>Ihr Foto</div><div>Ihr Foto</div><div>Ihr Foto</div></div></section>
<section><h2>Warum zu uns</h2><div class="why">
 <div><b>Sterile Instrumente</b><br>Hygiene nach höchstem Standard.</div>
 <div><b>Wir sprechen Deutsch, Russisch &amp; Ukrainisch</b><br>Beratung in Ihrer Sprache.</div>
 <div><b>{reviews} zufriedene Kundinnen</b><br>Bewertung {rating} von 5.</div></div></section>
<section class="contact"><h2>Kontakt</h2>{address}<br>Termine: online · WhatsApp · Instagram</section>
<footer>Entwurf – Vorschau für {name}</footer>
</body></html>"""

for L in LEADS:
    services = "".join(
        f'<div class="row"><span>{html.escape(s)}</span><b>{html.escape(p)}</b></div>'
        for s, p in L["services"])
    page = TPL.format(services=services, **{k: html.escape(str(v)) for k, v in L.items() if k != "services"})
    d = OUT / L["slug"]; d.mkdir(parents=True, exist_ok=True); (d / "index.html").write_text(page, encoding="utf-8")
    print("built", L["slug"])
