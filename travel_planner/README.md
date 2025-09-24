# Travel Planner - Planejador de Viagens Inteligente

Uma aplicação web completa desenvolvida em Flask que utiliza inteligência artificial (Google Gemini) para criar roteiros de viagem personalizados. A aplicação permite aos usuários inserir suas preferências de viagem e receber um roteiro detalhado com atrações, restaurantes, checklist e informações culturais.

## 🌟 Características Principais

- **Inteligência Artificial**: Integração com Google Gemini para geração de roteiros personalizados
- **Interface Moderna**: Design responsivo com Tailwind CSS seguindo paleta de cores vibrante
- **Geração de PDF**: Exportação de roteiros em formato PDF para impressão
- **Compartilhamento**: Sistema de links públicos para compartilhar roteiros
- **Personalização Completa**: Múltiplas opções de estilos, orçamento e ritmo de viagem
- **Mobile-First**: Design otimizado para dispositivos móveis

## 🎨 Design e Interface

A aplicação segue uma paleta de cores cuidadosamente selecionada:

- **Azul Turquesa (#1AB9C8)**: Cor principal, evocando mar e céu
- **Laranja Coral (#FF6B35)**: Destaques e energia
- **Bege Areia (#F5E6CA)**: Apoio e calor humano
- **Cinza Claro (#F9FAFB)**: Fundo limpo
- **Verde Esmeralda (#2ECC71)**: Botões de ação e confiança

### Tipografia
- **Títulos**: Poppins (moderno e legível)
- **Textos**: Inter (clean e fácil de ler)

## 🚀 Tecnologias Utilizadas

### Backend
- **Python 3.11+**
- **Flask 3.x** - Framework web
- **SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados
- **Google Generative AI** - Integração com Gemini
- **WeasyPrint** - Geração de PDF
- **Flask-CORS** - Suporte a CORS

### Frontend
- **Jinja2** - Template engine
- **Tailwind CSS** - Framework CSS via CDN
- **Lucide Icons** - Ícones modernos
- **JavaScript Vanilla** - Interatividade

### Dependências Principais
```
Flask>=3.1.1
google-generativeai>=0.8.5
weasyprint>=66.0
python-dotenv>=1.1.1
shortuuid>=1.0.13
markdown>=3.8.2
flask-cors>=6.0.0
```

## 📁 Estrutura do Projeto

```
travel_planner/
├── src/
│   ├── models/
│   │   └── trip_plan.py          # Modelo de dados para planos de viagem
│   ├── routes/
│   │   └── travel.py             # Rotas principais da aplicação
│   ├── services/
│   │   ├── gemini_service.py     # Integração com Google Gemini
│   │   └── pdf_service.py        # Geração de PDF
│   ├── templates/
│   │   ├── base.html             # Template base
│   │   ├── home.html             # Página inicial
│   │   ├── plan_form.html        # Formulário de criação
│   │   ├── itinerary.html        # Visualização do roteiro
│   │   └── itinerary_public.html # Versão pública/PDF
│   ├── static/                   # Arquivos estáticos
│   ├── database/
│   │   └── app.db               # Banco SQLite
│   └── main.py                  # Arquivo principal
├── venv/                        # Ambiente virtual
├── requirements.txt             # Dependências
├── .env.example                 # Exemplo de configuração
├── .env                         # Configurações (não versionado)
├── run_app.py                   # Script para executar
└── README.md                    # Esta documentação
```

## ⚙️ Configuração e Instalação

### 1. Pré-requisitos

- Python 3.11 ou superior
- Chave da API do Google Gemini

### 2. Obter Chave da API do Google Gemini

1. Acesse [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Faça login com sua conta Google
3. Clique em "Create API Key"
4. Copie a chave gerada

### 3. Instalação

1. **Clone ou baixe o projeto**
```bash
cd travel_planner
```

2. **Ative o ambiente virtual**
```bash
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. **Configure as variáveis de ambiente**
```bash
cp .env.example .env
```

4. **Edite o arquivo .env e adicione sua chave do Gemini**
```env
# IMPORTANTE: Substitua pela sua chave real do Google Gemini
GEMINI_API_KEY=sua_chave_gemini_aqui
FLASK_ENV=development
SECRET_KEY=travel_planner_secret_key_2024
```

### 4. Executar a Aplicação

```bash
# Método 1: Usando o script
python run_app.py

# Método 2: Usando o arquivo principal
python src/main.py
```

A aplicação estará disponível em: `http://localhost:5001`

## 🎯 Como Usar

### 1. Página Inicial
- Acesse a página inicial para ver uma visão geral da aplicação
- Clique em "Criar Meu Roteiro" para começar

### 2. Formulário de Criação
Preencha as seguintes informações:

**Destino**
- Cidade de destino (obrigatório)
- País (opcional - será inferido automaticamente para cidades conhecidas)

**Datas da Viagem**
- Data e hora de chegada
- Data e hora de partida

**Tipo de Viagem**
- Solo: Viajando sozinho(a)
- Casal: Viagem em casal
- Família: Viagem em família

**Orçamento**
- Econômico: Até R$ 200/dia
- Médio: R$ 200-500/dia
- Alto: Acima de R$ 500/dia

**Estilos de Viagem** (múltipla escolha)
- 🏛️ Cultural
- 🏔️ Aventura
- 🍽️ Gastronômico
- 🧘 Relaxante
- 🛍️ Compras
- 🌃 Vida Noturna
- ⛪ Religioso
- 👨‍👩‍👧‍👦 Familiar
- 💕 Romântico
- 🌿 Ecoturismo

**Ritmo de Viagem**
- Intenso: Muitas atividades por dia
- Moderado: Equilíbrio entre atividades e descanso
- Relaxante: Poucas atividades, mais tempo livre

### 3. Geração do Roteiro
- Após submeter o formulário, a IA criará seu roteiro personalizado
- O processo pode levar alguns minutos
- Você será redirecionado automaticamente para a página do roteiro

### 4. Visualização e Compartilhamento
- Visualize seu roteiro completo com todas as informações
- Baixe em PDF para levar na viagem
- Compartilhe o link público com outros viajantes
- Cada roteiro possui um código único de 10 caracteres

## 🤖 Integração com Gemini AI

A aplicação utiliza o Google Gemini para gerar roteiros personalizados. O prompt é cuidadosamente estruturado para incluir:

### Informações Processadas
- Dados da viagem (destino, datas, tipo, orçamento)
- Preferências de estilo e ritmo
- Duração calculada da viagem

### Saídas Geradas
- **Roteiro Diário**: Atividades organizadas por dia com horários sugeridos
- **Checklist de Viagem**: Documentos e itens essenciais
- **Informações sobre Moeda Local**: Taxa de câmbio e formas de pagamento
- **Resumo Cultural**: Curiosidades, etiqueta e frases úteis no idioma local

### Formatação
- Markdown estruturado com títulos e listas
- Emojis moderados (máximo 1 por item)
- Horários aproximados e específicos quando relevante
- Texto claro e conciso em português brasileiro

## 📄 Geração de PDF

O sistema de PDF utiliza WeasyPrint para criar documentos profissionais:

### Características
- Layout otimizado para impressão
- Cabeçalho com informações da viagem
- Quebras de página apropriadas
- Tipografia legível
- Cores adaptadas para impressão

### CSS Personalizado
- Fonte Arial para compatibilidade
- Margens adequadas (2cm)
- Numeração de páginas
- Cabeçalho e rodapé informativos

## 🗄️ Banco de Dados

### Modelo TripPlan
```python
class TripPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(20), unique=True)  # Código público
    
    # Informações da viagem
    destination_city = db.Column(db.String(100), nullable=False)
    destination_country = db.Column(db.String(100))
    arrival_datetime = db.Column(db.DateTime, nullable=False)
    departure_datetime = db.Column(db.DateTime, nullable=False)
    party_type = db.Column(db.String(20), nullable=False)
    budget_level = db.Column(db.String(20), nullable=False)
    styles = db.Column(db.Text)  # JSON string
    travel_pace = db.Column(db.String(20), nullable=False)
    
    # Saídas da IA
    itinerary_markdown = db.Column(db.Text)
    checklist_markdown = db.Column(db.Text)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### Funcionalidades do Modelo
- Geração automática de slug único
- Serialização/deserialização de estilos em JSON
- Cálculo automático de duração da viagem
- Conversão para dicionário para APIs

## 🛡️ Segurança e Privacidade

### Medidas Implementadas
- Variáveis de ambiente para chaves sensíveis
- Validação de entrada no frontend e backend
- Sanitização de dados antes do processamento
- CORS configurado para acesso controlado
- Slugs únicos para evitar acesso não autorizado

### Dados Coletados
- Apenas informações de viagem necessárias para o roteiro
- Nenhum dado pessoal sensível é armazenado
- Roteiros são identificados apenas por códigos únicos

## 🔧 Desenvolvimento e Manutenção

### Estrutura de Rotas
```python
@travel_bp.route('/')                    # Página inicial
@travel_bp.route('/plan/new')            # Formulário
@travel_bp.route('/plan', methods=['POST'])  # Criação
@travel_bp.route('/plan/<slug>')         # Visualização
@travel_bp.route('/plan/<slug>/public')  # Versão pública
@travel_bp.route('/plan/<slug>/pdf')     # Download PDF
```

### Filtros de Template
- `markdown`: Conversão de Markdown para HTML
- `format_datetime`: Formatação de datas
- `translate_*`: Tradução de valores para português

### Validações
- Datas: Partida posterior à chegada
- Estilos: Pelo menos um selecionado
- Campos obrigatórios: Cidade, datas, tipo, orçamento, ritmo

## 🚨 Tratamento de Erros

### Frontend
- Validação em tempo real
- Mensagens de erro contextuais
- Feedback visual para campos inválidos
- Auto-preenchimento inteligente de países

### Backend
- Try-catch em operações críticas
- Logs detalhados para debugging
- Fallbacks para falhas da IA
- Mensagens de erro amigáveis

### Recuperação
- Auto-refresh para roteiros em processamento
- Botão de "Tentar novamente" em falhas
- Preservação de dados em caso de erro parcial

## 📱 Responsividade

### Breakpoints
- **Mobile**: < 768px (design principal)
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px

### Adaptações Mobile
- Menu hambúrguer
- Formulários em coluna única
- Botões com tamanho adequado para toque
- Tipografia otimizada para telas pequenas

## 🎨 Customização

### Cores
Para alterar a paleta de cores, edite as variáveis CSS em `base.html`:
```javascript
tailwind.config = {
    theme: {
        extend: {
            colors: {
                'turquoise': '#1AB9C8',
                'coral': '#FF6B35',
                'sand': '#F5E6CA',
                'light-gray': '#F9FAFB',
                'emerald': '#2ECC71'
            }
        }
    }
}
```

### Estilos de Viagem
Para adicionar novos estilos, edite a constante em `trip_plan.py`:
```python
TRAVEL_STYLES = [
    'cultural', 'adventure', 'gastronomic', 'relax', 'shopping',
    'nightlife', 'religious', 'family', 'romantic', 'eco'
    # Adicione novos estilos aqui
]
```

## 🔄 Atualizações Futuras

### Funcionalidades Planejadas
- Sistema de usuários e login
- Histórico de roteiros
- Avaliações e comentários
- Integração com mapas
- Suporte a múltiplos idiomas
- API REST completa

### Melhorias Técnicas
- Cache de respostas da IA
- Otimização de performance
- Testes automatizados
- Deploy em produção
- Monitoramento e analytics

## 🆘 Solução de Problemas

### Problemas Comuns

**1. Erro "GEMINI_API_KEY não encontrada"**
- Verifique se o arquivo `.env` existe
- Confirme se a chave está corretamente configurada
- Reinicie a aplicação após alterar o `.env`

**2. Roteiro não é gerado**
- Verifique sua conexão com a internet
- Confirme se a chave do Gemini é válida
- Verifique os logs da aplicação para erros específicos

**3. PDF não é gerado**
- Verifique se o WeasyPrint está instalado corretamente
- Confirme se há roteiro disponível para gerar PDF
- Verifique permissões de escrita no sistema

**4. Aplicação não inicia**
- Confirme se o ambiente virtual está ativado
- Verifique se todas as dependências estão instaladas
- Confirme se a porta não está em uso

### Logs e Debug
Para ativar logs detalhados, altere em `main.py`:
```python
logging.basicConfig(level=logging.DEBUG)
```

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique esta documentação
2. Consulte os logs da aplicação
3. Verifique as configurações do ambiente
4. Confirme se todas as dependências estão instaladas

## 📄 Licença

Este projeto foi desenvolvido como uma aplicação de demonstração. Sinta-se livre para usar, modificar e distribuir conforme necessário.

---

**Desenvolvido com ❤️ usando Flask, Gemini AI e muito café ☕**

