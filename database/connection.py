from pymongo import MongoClient


def conectar():
    client = MongoClient(
        "mongodb+srv://lucas0220a_db_user:d24sHaNAMp07YUjH@cluster0.h21o4ic.mongodb.net/")
    db = client["todo_app"]
    return db["tasks"]
