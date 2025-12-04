from bson.objectid import ObjectId
from datetime import datetime, timezone


def criar_tarefa(collection, title, description):
    nova = {
        "title": title,
        "description": description,
        "status": "pendente",
        "createdAt": datetime.now(timezone.utc),
        "tags": [],
        "comments": []
    }
    return collection.insert_one(nova)


def listar_tarefas(collection):
    tarefas = list(collection.find())
    for t in tarefas:
        t["_id"] = str(t["_id"])
    return tarefas


def atualizar_tarefa(collection, task_id, novo_status):
    return collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": {"status": novo_status}}
    )


def remover_tarefa(collection, task_id):
    return collection.delete_one({"_id": ObjectId(task_id)})


def adicionar_comentario(collection, task_id, texto, autor):
    comentario = {
        "_id": str(ObjectId()),
        "text": texto,
        "author": autor,
        "createdAt": datetime.now(timezone.utc)
    }
    return collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$push": {"comments": comentario}}
    )
