import os
import tempfile
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration
import markdown
import logging

logger = logging.getLogger(__name__)

class PDFService:
    def __init__(self):
        self.font_config = FontConfiguration()
    
    def generate_pdf(self, trip_plan):
        """
        Gera PDF do roteiro de viagem
        
        Args:
            trip_plan: Objeto TripPlan com roteiro e checklist
            
        Returns:
            bytes: Conteúdo do PDF gerado
        """
        try:
            html_content = self._build_html_content(trip_plan)
            css_content = self._get_pdf_css()
            
            # Criar HTML temporário
            with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as temp_html:
                temp_html.write(html_content)
                temp_html_path = temp_html.name
            
            try:
                # Gerar PDF
                html_doc = HTML(filename=temp_html_path)
                css_doc = CSS(string=css_content, font_config=self.font_config)
                
                pdf_bytes = html_doc.write_pdf(stylesheets=[css_doc])
                
                return pdf_bytes
                
            finally:
                # Limpar arquivo temporário
                if os.path.exists(temp_html_path):
                    os.unlink(temp_html_path)
                    
        except Exception as e:
            logger.error(f"Erro ao gerar PDF: {str(e)}")
            raise Exception(f"Erro ao gerar PDF: {str(e)}")
    
    def _build_html_content(self, trip_plan):
        """Constrói o conteúdo HTML para o PDF"""
        
        # Converter markdown para HTML
        itinerary_html = ""
        checklist_html = ""
        
        if trip_plan.itinerary_markdown:
            itinerary_html = markdown.markdown(trip_plan.itinerary_markdown)
        
        if trip_plan.checklist_markdown:
            checklist_html = markdown.markdown(trip_plan.checklist_markdown)
        
        # Formatação das datas
        arrival_str = trip_plan.arrival_datetime.strftime("%d/%m/%Y")
        departure_str = trip_plan.departure_datetime.strftime("%d/%m/%Y")
        
        # Tradução dos valores
        party_translations = {
            'solo': 'Viajando Sozinho(a)',
            'couple': 'Casal',
            'family': 'Família'
        }
        
        budget_translations = {
            'low': 'Econômico',
            'medium': 'Médio',
            'high': 'Alto'
        }
        
        party_text = party_translations.get(trip_plan.party_type, trip_plan.party_type)
        budget_text = budget_translations.get(trip_plan.budget_level, trip_plan.budget_level)
        
        html_content = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Roteiro de Viagem - {trip_plan.destination_city}</title>
</head>
<body>
    <div class="header">
        <h1>🌍 Roteiro de Viagem</h1>
        <h2>{trip_plan.destination_city}{', ' + trip_plan.destination_country if trip_plan.destination_country else ''}</h2>
        <div class="trip-info">
            <p><strong>📅 Período:</strong> {arrival_str} a {departure_str}</p>
            <p><strong>👥 Tipo:</strong> {party_text}</p>
            <p><strong>💰 Orçamento:</strong> {budget_text}</p>
            <p><strong>🎯 Estilos:</strong> {', '.join(trip_plan.get_styles_list())}</p>
        </div>
    </div>
    
    <div class="content">
        {itinerary_html}
        
        <div class="page-break"></div>
        
        {checklist_html}
    </div>
    
    <div class="footer">
        <p>Roteiro gerado em {trip_plan.created_at.strftime("%d/%m/%Y às %H:%M")}</p>
        <p>Travel Planner - Seu companheiro de viagem inteligente</p>
    </div>
</body>
</html>
"""
        
        return html_content
    
    def _get_pdf_css(self):
        """Retorna o CSS para formatação do PDF"""
        return """
@page {
    size: A4;
    margin: 2cm;
    @top-center {
        content: "Roteiro de Viagem";
        font-family: 'Arial', sans-serif;
        font-size: 10pt;
        color: #666;
    }
    @bottom-center {
        content: "Página " counter(page) " de " counter(pages);
        font-family: 'Arial', sans-serif;
        font-size: 10pt;
        color: #666;
    }
}

body {
    font-family: 'Arial', sans-serif;
    line-height: 1.6;
    color: #333;
    margin: 0;
    padding: 0;
}

.header {
    text-align: center;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 3px solid #1AB9C8;
}

.header h1 {
    color: #1AB9C8;
    font-size: 28pt;
    margin: 0 0 10px 0;
    font-weight: bold;
}

.header h2 {
    color: #FF6B35;
    font-size: 20pt;
    margin: 0 0 20px 0;
    font-weight: normal;
}

.trip-info {
    background-color: #F9FAFB;
    padding: 15px;
    border-radius: 8px;
    border-left: 4px solid #2ECC71;
}

.trip-info p {
    margin: 5px 0;
    font-size: 11pt;
}

.content {
    margin-top: 20px;
}

h3 {
    color: #1AB9C8;
    font-size: 16pt;
    margin: 25px 0 15px 0;
    padding-bottom: 5px;
    border-bottom: 2px solid #F5E6CA;
}

h4 {
    color: #FF6B35;
    font-size: 14pt;
    margin: 20px 0 10px 0;
}

p {
    font-size: 11pt;
    margin: 8px 0;
    text-align: justify;
}

ul, ol {
    margin: 10px 0;
    padding-left: 20px;
}

li {
    font-size: 11pt;
    margin: 5px 0;
    line-height: 1.4;
}

strong {
    color: #2ECC71;
}

.page-break {
    page-break-before: always;
}

.footer {
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid #ddd;
    text-align: center;
    font-size: 9pt;
    color: #666;
}

.footer p {
    margin: 5px 0;
}

/* Estilo para tabelas se houver */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0;
}

th, td {
    border: 1px solid #ddd;
    padding: 8px;
    text-align: left;
    font-size: 10pt;
}

th {
    background-color: #F5E6CA;
    color: #333;
    font-weight: bold;
}

/* Quebras de página para seções principais */
h3:not(:first-of-type) {
    page-break-before: avoid;
}
"""

