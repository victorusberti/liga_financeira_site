"""Busca as cotações da faixa do site e grava cotacoes.json.
Roda no GitHub Actions (ver .github/workflows/cotacoes.yml). Fonte: Yahoo Finance (gráfico diário)."""
import json, urllib.request, urllib.parse, datetime

ATIVOS = [  # nome exibido, símbolo no Yahoo, formato
    ("Dólar",     "BRL=X",   "brl"),
    ("Ibovespa",  "^BVSP",   "pts"),
    ("Nasdaq",    "^IXIC",   "pts"),
    ("NYSE",      "^NYA",    "pts"),
    ("Bitcoin",   "BTC-USD", "usd"),
]

def cotacao(simbolo):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(simbolo) + "?range=1d&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    meta = json.load(urllib.request.urlopen(req, timeout=20))["chart"]["result"][0]["meta"]
    preco = meta["regularMarketPrice"]
    anterior = meta.get("previousClose") or meta.get("chartPreviousClose")  # fechamento do dia anterior
    var = (preco / anterior - 1) * 100 if anterior else None
    return preco, var

itens = []
for nome, simbolo, fmt in ATIVOS:
    try:
        preco, var = cotacao(simbolo)
        itens.append({"nome": nome, "valor": round(preco, 4), "var": None if var is None else round(var, 2), "fmt": fmt})
    except Exception as e:  # um ativo com erro não derruba os outros
        print("falhou", simbolo, e)

if itens:
    agora = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
    json.dump({"atualizado": agora, "fonte": "Yahoo Finance", "itens": itens},
              open("cotacoes.json", "w"), ensure_ascii=False, indent=1)
    print(len(itens), "cotações gravadas")
