from fastapi import FastAPI

# Cria a instância da aplicação FastAPI
app = FastAPI(
    title="Hidro Sense API",
    description="API para gestão e análise de dados de corpos hídricos.",
    version="0.1.0"
)

@app.get("/")
def read_root():
    """
    Endpoint raiz que retorna uma mensagem de boas-vindas.
    """
    return {"message": "Bem-vindo à API de Análise H2O!"}