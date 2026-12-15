# Terminal: pip install requests beautifulsoup4
import time, requests
from bs4 import BeautifulSoup

# Ejemplo 1: Descargar HTML con cabecera etica
url = 'https://books.toscrape.com/'
hdr = {'User-Agent': 'CursoPythonJPV/1.0 (Educativo)'}
html = requests.get(url, headers=hdr, timeout=10).text
soup = BeautifulSoup(html, 'html.parser')

# Ejemplo 2: Extraer catalogo con selectores CSS
for libro in soup.select('article.product_pod')[:3]:
    titulo = libro.h3.a['title']
    precio = libro.select_one('.price_color').text
    stock  = libro.select_one('.instock').text.strip()
    print(f'{titulo[:22]:22} | {precio} | {stock}')
    time.sleep(0.2)  # Pausa etica responsable
