"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import sys; sys.path.insert(0, str(HERE)); import logo
MARCA = logo.marca(); LET = logo.letreiro(cor1="#6CC46F")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Amatic+SC:wght@700&family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Lobster&family=Onest:wght@600;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;font-family:Onest,sans-serif;background:#1D5A35;color:#fff;position:relative}}
.az{{position:absolute;inset:0;opacity:.3;background:linear-gradient(90deg,rgba(0,0,0,.35) 2px,transparent 2px) 0 0/56px 56px,linear-gradient(rgba(0,0,0,.35) 2px,transparent 2px) 0 0/56px 56px,radial-gradient(circle at 30% 30%,#6f9a45 0,transparent 60%) 0 0/56px 56px,#4C6E31}}
.esq{{position:absolute;left:64px;top:56px;width:640px}}
.top{{display:flex;align-items:center;gap:22px}}
.lg{{width:150px;height:150px;flex:none}} .lg svg{{width:100%;height:100%}}
.let{{width:400px}} .let svg{{width:100%;height:auto;display:block}}
h1{{font-family:'Bricolage Grotesque';font-weight:800;font-size:66px;line-height:1.02;margin:34px 0 14px}}
h1 span{{font-family:Lobster;font-weight:400;color:#EDC94A;text-shadow:3px 3px 0 #0B0D0B}}
p{{font-size:26px;color:#E8F0E2;font-weight:600}}
.selos{{display:flex;gap:14px;margin-top:30px}}
.selos span{{background:#fff;color:#0B0D0B;border:3px solid #0B0D0B;border-radius:999px;padding:10px 20px;font-weight:700;font-size:22px;box-shadow:4px 4px 0 #0B0D0B}}
.selos span.a{{background:#EDC94A}}
.xic{{position:absolute;right:60px;top:40px;width:400px;height:550px;clip-path:polygon(9% 10%,14% 4%,32% 0,68% 0,86% 4%,91% 10%,91% 14%,88% 14%,79% 100%,21% 100%,12% 14%,9% 14%);background:#0B0D0B}}
.xic img{{width:100%;height:100%;object-fit:cover}}
.xic::before{{content:"";position:absolute;left:0;right:0;top:0;height:14%;z-index:1;background:repeating-linear-gradient(#0B0D0B 0 9px,rgba(255,255,255,.85) 9px 12px)}}
.leg{{position:absolute;right:60px;width:400px;bottom:14px;text-align:center;font-family:'Amatic SC';font-weight:700;font-size:40px;color:#EDC94A}}
</style></head><body><div class="az"></div>
<div class="esq"><div class="top"><div class="lg">{MARCA}</div><div class="let">{LET}</div></div>
<h1>Me, you and <span>the coffee.</span></h1><p>Brazilian kiosk on Talbot Street. Order ahead, your name on the cup.</p>
<div class="selos"><span class="a">4.8 on Google</span><span>18 Talbot St, Dublin 1</span></div></div>
<div class="xic"><img src="{IMG}/ketellyn.jpg" style="object-position:40% 50%"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
