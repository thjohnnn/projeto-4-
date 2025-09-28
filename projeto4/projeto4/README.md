# Projeto 4 - Minha Primeira API

API REST simples usando FastAPI que serve dados do dataset fornecido.

## Como rodar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Acesse [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) para ver a documentação e testar.

## Endpoints

- `GET /` — informações da API
- `GET /dados` — lista todos os registros
- `GET /dados/{item_id}` — busca registro por ID
