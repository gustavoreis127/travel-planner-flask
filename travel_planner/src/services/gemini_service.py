import os
import google.generativeai as genai
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY não encontrada nas variáveis de ambiente")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def generate_itinerary(self, trip_plan):
        """
        Gera roteiro de viagem usando Gemini AI
        
        Args:
            trip_plan: Objeto TripPlan com informações da viagem
            
        Returns:
            tuple: (itinerary_markdown, checklist_markdown)
        """
        try:
            prompt = self._build_prompt(trip_plan)
            
            response = self.model.generate_content(prompt)
            
            if not response.text:
                raise Exception("Resposta vazia do Gemini")
            
            # Dividir a resposta em roteiro e checklist
            content = response.text
            
            # Procurar pelas seções específicas
            itinerary_start = content.find("### 🗓️ Roteiro por Dia")
            checklist_start = content.find("### 🧾 Checklist de Viagem")
            
            if itinerary_start == -1 or checklist_start == -1:
                # Se não encontrar as seções específicas, retornar o conteúdo completo
                return content, self._extract_checklist_fallback(content)
            
            # Extrair roteiro (do início até o checklist)
            itinerary = content[itinerary_start:checklist_start].strip()
            
            # Extrair checklist (do checklist até o final ou próxima seção)
            cultural_start = content.find("### 🗺️ Resumo Cultural", checklist_start)
            if cultural_start != -1:
                checklist = content[checklist_start:cultural_start].strip()
                # Adicionar também o resumo cultural ao roteiro
                cultural_section = content[cultural_start:].strip()
                itinerary += "\n\n" + cultural_section
            else:
                checklist = content[checklist_start:].strip()
            
            return itinerary, checklist
            
        except Exception as e:
            logger.error(f"Erro ao gerar roteiro com Gemini: {str(e)}")
            raise Exception(f"Erro ao gerar roteiro: {str(e)}")
    
    def _build_prompt(self, trip_plan):
        """Constrói o prompt para o Gemini baseado no plano de viagem"""
        
        styles_text = ", ".join(trip_plan.get_styles_list())
        duration_days = trip_plan.get_duration_days()
        
        # Formatação das datas
        arrival_str = trip_plan.arrival_datetime.strftime("%d/%m/%Y às %H:%M")
        departure_str = trip_plan.departure_datetime.strftime("%d/%m/%Y às %H:%M")
        
        # Tradução dos valores para português
        party_translations = {
            'solo': 'viajando sozinho(a)',
            'couple': 'casal',
            'family': 'família'
        }
        
        budget_translations = {
            'low': 'econômico',
            'medium': 'médio',
            'high': 'alto'
        }
        
        pace_translations = {
            'intense': 'intenso',
            'moderate': 'moderado',
            'relax': 'relaxante'
        }
        
        party_text = party_translations.get(trip_plan.party_type, trip_plan.party_type)
        budget_text = budget_translations.get(trip_plan.budget_level, trip_plan.budget_level)
        pace_text = pace_translations.get(trip_plan.travel_pace, trip_plan.travel_pace)
        
        prompt = f"""
Você é um planejador de viagens especializado. Gere um roteiro completo, prático e organizado em português brasileiro.

REGRAS DE FORMATAÇÃO (obrigatórias):
- Use títulos Markdown com "###"
- Listas com "-" (hífen). Sem sublistas profundas
- 1 emoji no início por item, no máximo
- Inclua horários aproximados (manhã, tarde, noite) e, quando útil, horários fixos (ex.: 09:00)
- Sem símbolos estranhos. Texto claro e conciso em PT-BR
- Seja específico com nomes de lugares, restaurantes e atrações reais

DADOS DA VIAGEM:
- Destino: {trip_plan.destination_city}{', ' + trip_plan.destination_country if trip_plan.destination_country else ''}
- Chegada: {arrival_str}
- Partida: {departure_str}
- Companhia: {party_text}
- Orçamento: {budget_text}
- Estilos preferidos: {styles_text}
- Ritmo: {pace_text}
- Duração: {duration_days} dia(s)

TAREFAS:

1) Monte um ROTEIRO DIÁRIO com 3 a 5 atividades por dia, respeitando:
- Estilos preferidos, orçamento e ritmo
- Inclua: nome da atração/restaurante, breve descrição, faixa de preço estimada, e horário sugerido
- Sugira restaurantes locais autênticos para cada refeição
- Inclua tempo de deslocamento entre atividades

2) Crie um CHECKLIST de viagem personalizado:
- Documentos necessários (passaporte, visto, vacinas, seguro)
- Itens essenciais (eletrônicos, adaptador de tomada, medicamentos)
- Itens específicos para o tipo de viagem (família, casal, solo)
- Roupas adequadas para o clima e atividades

3) Inclua informações sobre MOEDA LOCAL:
- Nome da moeda e símbolo
- Taxa de câmbio aproximada (em relação ao Real)
- Dicas sobre onde trocar dinheiro
- Formas de pagamento aceitas (cartão, dinheiro, etc.)

4) Inclua um RESUMO CULTURAL:
- Curiosidades sobre a cidade/país
- Etiqueta básica e costumes locais
- 5 frases úteis no idioma local com pronúncia
- Dicas de gorjeta e negociação

SAÍDA OBRIGATÓRIA (nesta ordem exata):
### 🗓️ Roteiro por Dia
[Conteúdo do roteiro organizado por dias]

### 🧾 Checklist de Viagem
[Lista de itens essenciais]

### 💰 Informações sobre Moeda Local
[Detalhes sobre a moeda e pagamentos]

### 🗺️ Resumo Cultural e Frases Úteis
[Informações culturais e frases básicas]

Seja criativo, mas prático. Foque em experiências autênticas que correspondam aos estilos escolhidos.
"""
        
        return prompt
    
    def _extract_checklist_fallback(self, content):
        """Extrai checklist como fallback se não encontrar seções específicas"""
        lines = content.split('\n')
        checklist_lines = []
        in_checklist = False
        
        for line in lines:
            if 'checklist' in line.lower() or 'lista' in line.lower():
                in_checklist = True
            elif in_checklist and line.strip().startswith('-'):
                checklist_lines.append(line)
            elif in_checklist and line.strip().startswith('#'):
                break
        
        if checklist_lines:
            return '\n'.join(checklist_lines)
        
        # Fallback genérico
        return """
### 🧾 Checklist de Viagem

**Documentos:**
- Passaporte válido
- Visto (se necessário)
- Seguro viagem
- Comprovantes de reserva

**Itens Essenciais:**
- Adaptador de tomada
- Carregadores
- Medicamentos pessoais
- Roupas adequadas ao clima
"""

