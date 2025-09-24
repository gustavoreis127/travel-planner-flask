import os
import google.generativeai as genai
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self):
        api_key = "AIzaSyBVQ_kjn_PMk1k31vo7pVyceJSOMQlteKA"
        if not api_key:
            raise ValueError("GEMINI_API_KEY não encontrada nas variáveis de ambiente")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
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

REGRAS DE FORMATAÇÃO E ESTRUTURA (obrigatórias):
- Use títulos de seção com "###" (três hashes) e subtítulos de dias com "####" (quatro hashes).
- Use uma linha em branco entre cada título e o conteúdo seguinte.
- Use uma linha em branco para separar os dias do roteiro, garantindo um bom espaçamento visual.
- Listas devem usar "-" (hífen) ou "*" (asterisco). Sem sublistas profundas.
- 1 emoji no início de cada item, no máximo.
- Inclua horários aproximados (ex: Manhã, Tarde) e, quando útil, horários fixos (ex: 09:00).
- Seja específico com nomes de lugares, restaurantes e atrações reais.
- Mantenha a saída clara e concisa em português do Brasil.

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

TAREFAS DETALHADAS:

1) Crie um ROTEIRO DIÁRIO, organizado por dias e horários, respeitando:
- Sugira 3 a 5 atividades por dia, conforme o ritmo de viagem.
- Para cada atividade, inclua: nome da atração/restaurante, uma breve descrição, faixa de preço (ex: Baixo, Médio, Alto), e horário sugerido.
- Mencione o tempo de deslocamento entre as principais atividades (ex: "15 min de caminhada", "30 min de metrô").
- Para o estilo 'gastronômico', foque em experiências culinárias autênticas e variadas.

2) Crie um CHECKLIST de viagem completo e personalizado, com as seguintes seções:
- Documentos essenciais (passaporte, visto, passagens, etc.)
- Itens de bagagem (eletrônicos, adaptador de tomada, kit de higiene)
- Itens específicos (ex: para família, casal, ou aventuras específicas)
- Roupas e calçados (adaptados ao clima e tipo de atividade)

3) Forneça INFORMAÇÕES SOBRE A MOEDA LOCAL, incluindo:
- Nome e símbolo da moeda (ex: Euro, €).
- Uma taxa de câmbio aproximada em relação ao Real (R$).
- Dicas práticas sobre onde e como trocar dinheiro.
- Informações sobre o uso de cartões de crédito e débito no local.

4) Inclua um RESUMO CULTURAL, abordando os seguintes pontos:
- Breves curiosidades sobre a história ou cultura da cidade/país.
- Etiqueta básica e costumes sociais (ex: gorjeta, comportamento em locais religiosos).
- 5 frases úteis no idioma local, incluindo uma pronúncia simples ou a tradução literal.

SAÍDA FINAL (nesta ordem exata, com espaçamento):
### 🗓️ Roteiro por Dia
[Conteúdo do roteiro, com títulos #### para cada dia e uma linha em branco entre eles.]

### 🧾 Checklist de Viagem
[Conteúdo do checklist.]

### 💰 Informações sobre Moeda Local
[Conteúdo da seção de moeda.]

### 🗺️ Resumo Cultural e Frases Úteis
[Conteúdo da seção de resumo cultural.]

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

