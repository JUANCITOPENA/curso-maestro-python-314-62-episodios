import requests
# Ejemplo 1: Consultar Top 5 Criptos + variacion 24h
url = 'https://api.coingecko.com/api/v3/simple/price'
params = {
    'ids': 'bitcoin,ethereum,solana,binancecoin,ripple',
    'vs_currencies': 'usd',
    'include_24hr_change': 'true',
}
resp = requests.get(url, params=params, timeout=10)
resp.raise_for_status()
mercado = resp.json()

# Ejemplo 2: Tablero en vivo + motor de alertas (+3%)
for moneda, info in mercado.items():
    precio, var = info['usd'], info['usd_24h_change']
    alerta = ' << ALERTA +3%' if var >= 3.0 else ''
    print(f'{moneda.upper():11} US$ {precio:10,.2f} ({var:+.1f}%){alerta}')
