"""Monta a pasta `publicar`, a única que vai para o ar. Rode de novo sempre que mudar o index.html."""
import base64, hashlib, re, shutil
from pathlib import Path

aqui = Path(__file__).resolve().parent
saida = aqui / "publicar"
html = (aqui / "index.html").read_text(encoding="utf-8")


def hashes(tag):
    # Só roda no navegador o que tiver exatamente este conteúdo.
    blocos = re.findall(rf"<{tag}\b[^>]*>(.*?)</{tag}>", html, re.S)
    assert blocos, f"nenhum <{tag}> encontrado"
    return " ".join(
        "'sha256-" + base64.b64encode(hashlib.sha256(b.encode()).digest()).decode() + "'" for b in blocos
    )


csp = (
    f"default-src 'none'; script-src {hashes('script')}; style-src {hashes('style')}; "
    "font-src data:; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
)
cabecalhos = f"""/*
  Content-Security-Policy: {csp}
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
  Strict-Transport-Security: max-age=15552000
"""
assert max(map(len, cabecalhos.splitlines())) < 2000

saida.mkdir(exist_ok=True)
for nome in ("index.html", "og.png", "apple-touch-icon.png", "robots.txt", "sitemap.xml"):
    shutil.copyfile(aqui / nome, saida / nome)
(saida / "_headers").write_text(cabecalhos, encoding="utf-8", newline="\n")
print("Pronto:", ", ".join(sorted(p.name for p in saida.iterdir())))
