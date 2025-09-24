from flask import Blueprint, render_template, request, jsonify
import logging
from ..services.gemini_service import GeminiService

logger = logging.getLogger(__name__)

travel_bp = Blueprint("travel", __name__)

@travel_bp.route("/")
def index():
    """Página inicial com o formulário de planejamento."""
    return render_template("index.html")

@travel_bp.route("/api/generate_itinerary", methods=["POST"])
def generate_itinerary():
    """API endpoint para gerar o roteiro de viagem."""
    try:
        data = request.get_json()
        prompt = data.get("prompt")

        if not prompt:
            return jsonify({"error": "Prompt não fornecido."}), 400

        gemini_service = GeminiService()
        itinerary = gemini_service.generate_itinerary_from_prompt(prompt)

        return jsonify({"itinerary": itinerary})

    except Exception as e:
        logger.error(f"Erro ao gerar roteiro: {str(e)}")
        return jsonify({"error": "Erro interno ao gerar roteiro."}), 500


