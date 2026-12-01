import os
import random
from flask import Flask, jsonify, request
from flask_cors import CORS
from supabase import create_client

app = Flask(__name__)
CORS(app)
app.json.ensure_ascii = False

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

supabase = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.get("/")
def home():
    return jsonify({"status": "ok", "message": "Бэкенд работает"})


@app.get("/stats")
def stats():
    if supabase is None:
        return jsonify({"error": "Supabase не настроен"}), 500
    result = supabase.table("tasks").select("id", count="exact").execute()
    return jsonify({"total_tasks": result.count})


@app.post("/echo")
def echo():
    data = request.get_json(silent=True) or {}
    return jsonify({"you_sent": data})


@app.post("/describe")
def describe():
    data = request.get_json(silent=True) or {}
    product = data.get("product", "")

    if not isinstance(product, str) or not product.strip():
        return jsonify({"error": "Введите название задачи"}), 400

    product = product.strip()
    templates = [
        f"Задача «{product}» — важный шаг к достижению поставленной цели. Выполните её последовательно и проверьте результат.",
        f"Для выполнения задачи «{product}» определите необходимые действия, распределите их по этапам и отметьте завершение.",
        f"«{product}» поможет продвинуться в работе. Начните с подготовки, затем выполните основные действия и проверьте итог.",
        f"План выполнения задачи «{product}»: уточнить детали, подготовить всё необходимое, выполнить работу и проверить результат."
    ]

    return jsonify({"description": random.choice(templates)})


@app.get("/hello")
def hello():
    name = request.args.get("name", "гость")
    return jsonify({"hello": name})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
