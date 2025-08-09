
import fitz
import os
import re

def extraerTextosPDF(rutasDocumentos):
    """
    Convierte una lista de PDFs a texto, guardando cada uno como oferenteN.txt en ./documents.
    La numeración N continúa según los archivos existentes.
    Retorna la lista de rutas de los archivos de texto generados.
    """
    # Asegurar que la carpeta exista
    os.makedirs("./documents", exist_ok=True)

    # Buscar el último número de oferente existente
    existentes = os.listdir("./documents")
    patron = re.compile(r"oferente(\d+)\.txt$")
    numeros = [int(m.group(1)) for f in existentes if (m := patron.match(f))]
    ultimo = max(numeros) if numeros else 0

    rutas_txt = []
    for i, ruta_pdf in enumerate(rutasDocumentos, start=1):
        texto = ""
        with fitz.open(ruta_pdf) as pdf:
            for pagina in pdf:
                textoDePagina = pagina.get_text()
                texto = texto + textoDePagina + " "
        nombre_txt = f"oferente{ultimo + i}.txt"
        ruta_txt = os.path.join("./documents", nombre_txt)
        with open(ruta_txt, "w", encoding="utf-8") as archivo:
            archivo.write(texto)
        rutas_txt.append(ruta_txt)
    return rutas_txt
