"""Logo do Vamo no Brasileiro redesenhado em vetor: o copo para viagem correndo, "COFFEE TAKE AWAY",
dentro do círculo pincelado amarelo (avatar do Instagram). Letras em Amatic SC Bold convertidas em caminho."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE = pathlib.Path(__file__).resolve().parent

def texto(fonte, s, cx, base, tam, esp=0.0, largura=None):
    f = TTFont(HERE / "fontes" / fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    k = tam / upm; nomes = [cmap[ord(c)] for c in s]
    w = sum(gs[n].width for n in nomes) * k + esp * (len(s) - 1)
    sx = (largura / w) if largura else 1.0
    x = cx - w * sx / 2; pen = SVGPathPen(gs)
    for n in nomes:
        tp = TransformPen(pen, (k * sx, 0, 0, -k, x, base)); gs[n].draw(tp)
        x += (gs[n].width * k + esp) * sx
    return pen.getCommands()

AM = "#EDC94A"
def partes(letras=True):
    """Partes do copo correndo (viewBox 0 0 200 200), separadas para animar."""
    L = '<g fill="none" stroke="#0B0D0B" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">'
    p = {}
    p["braco_e"] = L + '<path d="M70 96 L54 104 L47 125"/><path d="M47 125 l-5 3 M47 125 l1 6 M47 125 l4 4"/></g>'
    p["braco_d"] = L + '<path d="M130 94 L147 86 L153 70"/><path d="M153 70 l-3 -6 M153 70 l3 -5 M153 70 l6 -1"/></g>'
    p["perna_e"] = L + '<path d="M88 160 L80 172 L64 170"/></g><path fill="#0B0D0B" d="M60 166 q-6 4 -2 9 l9 0 q2 -6 -7 -9z"/>'
    p["perna_d"] = L + '<path d="M114 160 L124 170 L120 184"/></g><path fill="#0B0D0B" d="M116 182 q-1 7 4 8 l10 -1 q0 -6 -14 -7z"/>'
    p["vapor"] = L + '<path d="M99 40 V30 Q99 23 106 23 L111 25"/></g>'
    p["corpo"] = ('<path fill="#0B0D0B" d="M66 64 Q66 40 100 39 Q134 40 134 64z"/>'
                  '<path stroke="#fff" stroke-width="1.8" d="M76 48 h48 M70 54 h60 M67 60 h66"/>'
                  '<path fill="#0B0D0B" d="M68 64 h64 l-8 98 q-1 4 -5 4 h-38 q-4 0 -5 -4z"/>')
    p["letras"] = "".join(f'<path fill="#fff" stroke="#fff" stroke-width="1.3" stroke-linejoin="round" d="{texto("amatic.woff", w, 100, y, 31, 1, lw)}"/>'
                          for w, y, lw in (("COFFEE", 96, 50), ("TAKE", 123, 40), ("AWAY", 150, 42))) if letras else ""
    return p

def copo(letras=True):
    p = partes(letras)
    return p["braco_e"] + p["braco_d"] + p["perna_e"] + p["perna_d"] + p["vapor"] + p["corpo"] + p["letras"]

def anel(cor=AM):
    return (f'<g fill="none" stroke="{cor}" stroke-linecap="round">'
            '<path stroke-width="12" d="M140 28 A82 82 0 1 0 176 132"/>'
            '<path stroke-width="5" d="M30 70 A76 76 0 0 1 120 25"/>'
            '<path stroke-width="2.4" d="M128 22 A84 84 0 0 1 184 96"/>'
            '<path stroke-width="1.6" opacity=".8" d="M132 30 A76 76 0 0 1 177 90"/>'
            '<path stroke-width="1.2" opacity=".7" d="M124 16 A90 90 0 0 1 188 84"/></g>')

def marca(bg=True):
    fundo = '<circle cx="100" cy="100" r="98" fill="#fff"/>' if bg else ""
    return f'<svg viewBox="0 0 200 200" aria-hidden="true">{fundo}{anel()}<g transform="translate(100 104) rotate(6) scale(.8) translate(-100 -104)">{copo()}</g></svg>'

if __name__ == "__main__":
    (HERE / "logo-teste.svg").write_text(marca().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))

def letreiro(cor1="#2E8B3E", cor2="#EDC94A", contorno="#0B0D0B"):
    """'Vamo no' + 'Brasileiro' em Lobster (como o mural), em vetor. viewBox 0 0 300 120."""
    a = texto("lobster.woff", "Vamo no", 150, 44, 44)
    b = texto("lobster.woff", "Brasileiro", 150, 104, 66)
    return ('<svg viewBox="0 0 300 120" role="img" aria-label="Vamo no Brasileiro">'
            f'<path d="{a}" fill="{cor1}" stroke="{contorno}" stroke-width="5" paint-order="stroke" stroke-linejoin="round"/>'
            f'<path d="{b}" fill="{cor2}" stroke="{contorno}" stroke-width="6" paint-order="stroke" stroke-linejoin="round"/></svg>')
