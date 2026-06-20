from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def retornar_dados():
    return {
        "matricula": "2024118ISINF0058",
        "Nome": "Rayanne Santos Fontes"
    }