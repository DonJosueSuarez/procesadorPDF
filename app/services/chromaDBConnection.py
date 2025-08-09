
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter

# Rutas de los documentos de texto
rutaDocumentos = ["./documents/oferente1.txt", "./documents/oferente2.txt"]

# Cargar y acumular el contenido de los documentos
contenidoDeDocumentos = []
for ruta in rutaDocumentos:
  loader = TextLoader(file_path=ruta, encoding="utf-8")
  documento = loader.load()
  contenidoDeDocumentos += documento

# Partir en chunks
cortador = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = cortador.split_documents(contenidoDeDocumentos)