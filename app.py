from flask import Flask, jsonify
from sqlalchemy import desc
import logging

from database import SessionLocal
from models import MicrodadosCenso
from schemas import RankingIESchema

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api")

@app.route("/instituicoesensino/ranking/<int:ano>")
def ranking(ano):
    if ano not in [2022, 2023, 2024]:
        return jsonify({"erro": "Ano inválido"}), 400

    logger.info(f"Ranking solicitado para {ano}")

    db = SessionLocal()

    resultados = (
        db.query(MicrodadosCenso)
        .filter(MicrodadosCenso.nu_ano_censo == ano)
        .order_by(desc(MicrodadosCenso.qt_mat_total))
        .limit(10)
        .all()
    )

    resposta = []
    for i, item in enumerate(resultados, start=1):
        data = RankingIESchema().dump(item)
        data["nu_ranking"] = i
        resposta.append(data)

    db.close()
    return jsonify(resposta)
