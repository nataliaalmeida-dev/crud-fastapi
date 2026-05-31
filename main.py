from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# banco em memória
usuarios = []
contador_id = 1


class Usuario(BaseModel):
    nome: str
    email: str


# GET todos
@app.get("/usuarios")
def listar():
    return usuarios


# GET por id
@app.get("/usuarios/{id}")
def buscar(id: int):
    for u in usuarios:
        if u["id"] == id:
            return u
    raise HTTPException(status_code=404, detail="Usuário não encontrado")


# POST
@app.post("/usuarios")
def criar(usuario: Usuario):
    global contador_id

    novo = {
        "id": contador_id,
        "nome": usuario.nome,
        "email": usuario.email
    }

    usuarios.append(novo)
    contador_id += 1

    return novo


# PUT
@app.put("/usuarios/{id}")
def atualizar(id: int, usuario: Usuario):
    for u in usuarios:
        if u["id"] == id:
            u["nome"] = usuario.nome
            u["email"] = usuario.email
            return u

    raise HTTPException(status_code=404, detail="Usuário não encontrado")


# DELETE
@app.delete("/usuarios/{id}")
def deletar(id: int):
    for u in usuarios:
        if u["id"] == id:
            usuarios.remove(u)
            return {"mensagem": "Usuário removido"}

    raise HTTPException(status_code=404, detail="Usuário não encontrado")
