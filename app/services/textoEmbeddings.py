
from langchain_openai import OpenAIEmbeddings  # Utilitario para vectorizar sobre Chroma
from langchain_community.vectorstores import Chroma
import chromaDBConnection
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory

from langchain.chains.retrieval_qa.base import RetrievalQA



# Nos conectamos al modelo que hará los embeddings
llmEmbedding = OpenAIEmbeddings(
    model="text-embedding-3-small",
    openai_api_key = ""
)

# Crear y poblar la colección con LangChain
db = Chroma.from_documents(
    documents=chromaDBConnection.chunks,
    embedding=llmEmbedding,
    persist_directory="./documents/bc_contratos",
    collection_name="contratos"
)

""" # Imprimir el embedding del primer chunk si existe
if chromaDBConnection.chunks:
    texto = chromaDBConnection.chunks[0].page_content
    vector = llmEmbedding.embed_query(texto)
    print("Primer embedding generado:", vector)
else:
    print("No hay chunks disponibles para generar embedding.") """
    
""" baseDeConocimiento = db.as_retriever()

llm = ChatOpenAI(
  model = "gpt-4.1",
  openai_api_key = "",
  temperature = 0.2,
)

memoria = ConversationBufferMemory()

#Agregamos la "personalidad" a nuestra IA
memoria.chat_memory.add_ai_message("""
# Revisa los siguientes documentos y haz un resumen de los puntos más importantes.
""")


# Creación del chat avanzado con la nueva API
chat = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=baseDeConocimiento,
    memory=memoria,
    chain_type="stuff"
)

respuesta = chat.invoke("¿Cuáles son los puntos más importantes de los documentos?")

print(respuesta) """
