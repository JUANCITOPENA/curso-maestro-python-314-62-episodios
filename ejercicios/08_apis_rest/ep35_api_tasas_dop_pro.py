import requests
# Ejemplo 1: Consultar Top 5 divisas frente a DOP
url = 'https://open.er-api.com/v6/latest/DOP'
try:
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    tasas = resp.json()['rates']
    for cod in ['USD', 'EUR', 'GBP', 'CAD', 'MXN']:
        valor_rd = 1 / tasas[cod]
        print(f'1 {cod}  =  RD$ {valor_rd:,.2f}')

    # Ejemplo 2: Conversor comercial USD -> RD$
    monto_usd = 500.00
    total_rd = monto_usd * (1 / tasas['USD'])
    print(f'Factura US$ {monto_usd:,.2f} -> RD$ {total_rd:,.2f}')
except requests.RequestException as err:
    print(f'Sin conexion a tasas en vivo: {err}')
