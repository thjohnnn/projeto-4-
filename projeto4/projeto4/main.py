from pathlib import Path
from typing import List, Dict, Any
import pandas as pd
from fastapi import FastAPI, HTTPException, Query

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "dados" / "dataset.csv"

try:
    df = pd.read_csv(CSV_PATH)
except Exception as e:
    raise RuntimeError(f"Erro ao carregar dataset: {e}")

# Garante que exista coluna 'id'
if "id" not in df.columns:
    df.insert(0, "id", range(1, len(df) + 1))

REGISTROS: List[Dict[str, Any]] = df.to_dict(orient="records")

app = FastAPI(
    title="Projeto 4 - Minha Primeira API",
    description="API para servir dados do dataset fornecido",
    version="1.0.0",
)

@app.get("/")
def home():
    return {
        "projeto": "Minha Primeira API",
        "descricao": "API para servir dados do dataset do trabalho",
        "total_registros": len(REGISTROS)
    }

@app.get("/dados")
def listar_todos(limite: int = Query(50, ge=1, le=500)):
    return REGISTROS[:limite]

@app.get("/dados/{item_id}")
def buscar_por_id(item_id: int):
    for item in REGISTROS:
        if int(item.get("id")) == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Item com id={item_id} não encontrado.")
