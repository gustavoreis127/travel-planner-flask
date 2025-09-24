from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json
import shortuuid

# db = SQLAlchemy() # Comentado pois a nova interface não usa o DB diretamente

class TripPlan(): # Alterado para classe normal, pois não é mais um modelo SQLAlchemy
    # __tablename__ = 'trip_plans' # Comentado
    
    # id = db.Column(db.Integer, primary_key=True) # Comentado
    # slug = db.Column(db.String(20), unique=True, nullable=False, default=lambda: shortuuid.uuid()[:10]) # Comentado
    
    # Informações da viagem (mantidas como atributos para compatibilidade com _build_prompt)
    destination_city = ""
    destination_country = ""
    arrival_datetime = datetime.now()
    departure_datetime = datetime.now()
    party_type = ""
    budget_level = ""
    styles = "[]"
    travel_pace = ""
    
    # Saídas da IA (mantidas como atributos)
    itinerary_markdown = ""
    checklist_markdown = ""
    
    # Timestamps (mantidos como atributos)
    created_at = datetime.utcnow()
    updated_at = datetime.utcnow()
    
    def __init__(self, **kwargs):
        # super(TripPlan, self).__init__(**kwargs) # Comentado
        # if not self.slug:
        #     self.slug = shortuuid.uuid()[:10]
        pass # Não faz nada no construtor para esta versão simplificada
    
    def get_styles_list(self):
        """Retorna a lista de estilos como lista Python"""
        if self.styles:
            return json.loads(self.styles)
        return []
    
    def set_styles_list(self, styles_list):
        """Define a lista de estilos a partir de uma lista Python"""
        self.styles = json.dumps(styles_list)
    
    def get_duration_days(self):
        """Calcula a duração da viagem em dias"""
        if self.arrival_datetime and self.departure_datetime:
            delta = self.departure_datetime - self.arrival_datetime
            return max(1, delta.days)
        return 1
    
    def to_dict(self):
        """Converte o objeto para dicionário"""
        return {
            'id': None,
            'slug': None,
            'destination_city': self.destination_city,
            'destination_country': self.destination_country,
            'arrival_datetime': self.arrival_datetime.isoformat() if self.arrival_datetime else None,
            'departure_datetime': self.departure_datetime.isoformat() if self.departure_datetime else None,
            'party_type': self.party_type,
            'budget_level': self.budget_level,
            'styles': self.get_styles_list(),
            'travel_pace': self.travel_pace,
            'itinerary_markdown': self.itinerary_markdown,
            'checklist_markdown': self.checklist_markdown,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

# Constantes para validação (mantidas para compatibilidade, mas não usadas pela nova interface)
PARTY_TYPES = ['solo', 'couple', 'family']
BUDGET_LEVELS = ['low', 'medium', 'high']
TRAVEL_PACES = ['intense', 'moderate', 'relax']
TRAVEL_STYLES = [
    'cultural', 'adventure', 'gastronomic', 'relax', 'shopping', 
    'nightlife', 'religious', 'family', 'romantic', 'eco'
]


