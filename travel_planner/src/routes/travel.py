from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, make_response
from datetime import datetime
import json
import logging
from src.models.trip_plan import db, TripPlan, PARTY_TYPES, BUDGET_LEVELS, TRAVEL_PACES, TRAVEL_STYLES
from src.services.gemini_service import GeminiService
from src.services.pdf_service import PDFService

logger = logging.getLogger(__name__)

travel_bp = Blueprint('travel', __name__)

@travel_bp.route('/')
def home():
    """Página inicial"""
    return render_template('home.html')

@travel_bp.route('/plan/new')
def plan_form():
    """Formulário para criar novo plano de viagem"""
    return render_template('plan_form.html', 
                         party_types=PARTY_TYPES,
                         budget_levels=BUDGET_LEVELS,
                         travel_paces=TRAVEL_PACES,
                         travel_styles=TRAVEL_STYLES)

@travel_bp.route('/plan', methods=['POST'])
def create_plan():
    """Cria um novo plano de viagem"""
    try:
        # Validar dados do formulário
        destination_city = request.form.get('destination_city', '').strip()
        destination_country = request.form.get('destination_country', '').strip()
        arrival_date = request.form.get('arrival_date')
        arrival_time = request.form.get('arrival_time')
        departure_date = request.form.get('departure_date')
        departure_time = request.form.get('departure_time')
        party_type = request.form.get('party_type')
        budget_level = request.form.get('budget_level')
        travel_pace = request.form.get('travel_pace')
        styles = request.form.getlist('styles')
        
        # Validações básicas
        errors = []
        
        if not destination_city:
            errors.append("Cidade de destino é obrigatória")
        
        if not arrival_date or not arrival_time:
            errors.append("Data e hora de chegada são obrigatórias")
        
        if not departure_date or not departure_time:
            errors.append("Data e hora de partida são obrigatórias")
        
        if party_type not in PARTY_TYPES:
            errors.append("Tipo de viagem inválido")
        
        if budget_level not in BUDGET_LEVELS:
            errors.append("Nível de orçamento inválido")
        
        if travel_pace not in TRAVEL_PACES:
            errors.append("Ritmo de viagem inválido")
        
        if not styles:
            errors.append("Selecione pelo menos um estilo de viagem")
        
        for style in styles:
            if style not in TRAVEL_STYLES:
                errors.append(f"Estilo de viagem inválido: {style}")
        
        # Validar datas
        try:
            arrival_datetime = datetime.strptime(f"{arrival_date} {arrival_time}", "%Y-%m-%d %H:%M")
            departure_datetime = datetime.strptime(f"{departure_date} {departure_time}", "%Y-%m-%d %H:%M")
            
            if departure_datetime <= arrival_datetime:
                errors.append("Data de partida deve ser posterior à data de chegada")
                
        except ValueError:
            errors.append("Formato de data/hora inválido")
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return redirect(url_for('travel.plan_form'))
        
        # Criar plano de viagem
        trip_plan = TripPlan(
            destination_city=destination_city,
            destination_country=destination_country if destination_country else None,
            arrival_datetime=arrival_datetime,
            departure_datetime=departure_datetime,
            party_type=party_type,
            budget_level=budget_level,
            travel_pace=travel_pace
        )
        
        trip_plan.set_styles_list(styles)
        
        # Salvar no banco para obter ID e slug
        db.session.add(trip_plan)
        db.session.commit()
        
        # Gerar roteiro com Gemini
        try:
            gemini_service = GeminiService()
            itinerary, checklist = gemini_service.generate_itinerary(trip_plan)
            
            trip_plan.itinerary_markdown = itinerary
            trip_plan.checklist_markdown = checklist
            
            db.session.commit()
            
        except Exception as e:
            logger.error(f"Erro ao gerar roteiro: {str(e)}")
            flash(f"Erro ao gerar roteiro: {str(e)}", 'error')
            # Manter o plano mesmo se falhar a geração
            db.session.commit()
        
        return redirect(url_for('travel.view_plan', slug=trip_plan.slug))
        
    except Exception as e:
        logger.error(f"Erro ao criar plano: {str(e)}")
        flash(f"Erro interno: {str(e)}", 'error')
        return redirect(url_for('travel.plan_form'))

@travel_bp.route('/plan/<slug>')
def view_plan(slug):
    """Visualiza um plano de viagem"""
    trip_plan = TripPlan.query.filter_by(slug=slug).first_or_404()
    
    return render_template('itinerary.html', trip_plan=trip_plan)

@travel_bp.route('/plan/<slug>/public')
def view_plan_public(slug):
    """Visualização pública do plano (para compartilhamento)"""
    trip_plan = TripPlan.query.filter_by(slug=slug).first_or_404()
    
    return render_template('itinerary_public.html', trip_plan=trip_plan)

@travel_bp.route('/plan/<slug>/pdf')
def download_pdf(slug):
    """Gera e baixa PDF do roteiro"""
    try:
        trip_plan = TripPlan.query.filter_by(slug=slug).first_or_404()
        
        if not trip_plan.itinerary_markdown:
            flash("Roteiro ainda não foi gerado", 'error')
            return redirect(url_for('travel.view_plan', slug=slug))
        
        pdf_service = PDFService()
        pdf_bytes = pdf_service.generate_pdf(trip_plan)
        
        # Criar resposta com PDF
        response = make_response(pdf_bytes)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = f'attachment; filename="roteiro_{trip_plan.destination_city}_{trip_plan.slug}.pdf"'
        
        return response
        
    except Exception as e:
        logger.error(f"Erro ao gerar PDF: {str(e)}")
        flash(f"Erro ao gerar PDF: {str(e)}", 'error')
        return redirect(url_for('travel.view_plan', slug=slug))

@travel_bp.route('/api/plan/<slug>')
def api_get_plan(slug):
    """API endpoint para obter dados do plano"""
    trip_plan = TripPlan.query.filter_by(slug=slug).first_or_404()
    return jsonify(trip_plan.to_dict())

# Filtros para templates
@travel_bp.app_template_filter('markdown')
def markdown_filter(text):
    """Filtro para converter markdown em HTML"""
    if not text:
        return ""
    
    import markdown
    return markdown.markdown(text, extensions=['nl2br'])

@travel_bp.app_template_filter('format_datetime')
def format_datetime_filter(dt, format='%d/%m/%Y às %H:%M'):
    """Filtro para formatar datetime"""
    if not dt:
        return ""
    return dt.strftime(format)

@travel_bp.app_template_filter('translate_party_type')
def translate_party_type_filter(party_type):
    """Traduz tipo de viagem para português"""
    translations = {
        'solo': 'Viajando Sozinho(a)',
        'couple': 'Casal',
        'family': 'Família'
    }
    return translations.get(party_type, party_type)

@travel_bp.app_template_filter('translate_budget')
def translate_budget_filter(budget):
    """Traduz orçamento para português"""
    translations = {
        'low': 'Econômico',
        'medium': 'Médio',
        'high': 'Alto'
    }
    return translations.get(budget, budget)

@travel_bp.app_template_filter('translate_pace')
def translate_pace_filter(pace):
    """Traduz ritmo para português"""
    translations = {
        'intense': 'Intenso',
        'moderate': 'Moderado',
        'relax': 'Relaxante'
    }
    return translations.get(pace, pace)

