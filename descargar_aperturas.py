import urllib.request
import json

base_url = "https://raw.githubusercontent.com/lichess-org/chess-openings/master/"
archivos = ["a.tsv", "b.tsv", "c.tsv", "d.tsv", "e.tsv"]

aperturas = []

for archivo in archivos:
    print(f"Descargando {archivo}...")
    url = base_url + archivo
    urllib.request.urlretrieve(url, archivo)
    
    with open(archivo, encoding="utf-8") as f:
        next(f)
        for linea in f:
            partes = linea.strip().split("\t")
            if len(partes) >= 3:
                aperturas.append({
                    "eco": partes[0],
                    "nombre": partes[1],
                    "movimientos": partes[2].split()
                })

with open("aperturas.json", "w", encoding="utf-8") as f:
    json.dump(aperturas, f, ensure_ascii=False, indent=2)

print(f"Listo. Se descargaron {len(aperturas)} aperturas en total.")