document.addEventListener("DOMContentLoaded", () => {
    const travelForm = document.getElementById("travelForm");
    const loadingDiv = document.getElementById("loading");
    const resultsDiv = document.getElementById("results");
    const itineraryContent = document.getElementById("itinerary-content");

    travelForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        loadingDiv.style.display = "block";
        resultsDiv.style.display = "none";
        itineraryContent.innerHTML = "";

        const destination = document.getElementById("destination").value;
        const duration = document.getElementById("duration").value;
        const budget = document.getElementById("budget").value;
        const selectedInterests = Array.from(document.querySelectorAll("input[name=\"interests\"]:checked"))
                                     .map(cb => cb.value);

        // Validação de interesses
        if (selectedInterests.length === 0 || selectedInterests.length > 3) {
            alert("Por favor, selecione entre 1 e 3 interesses.");
            loadingDiv.style.display = "none";
            return;
        }

        const prompt = `Crie um roteiro de viagem detalhado para ${destination} por ${duration} dias, com orçamento ${budget}. Os interesses principais são: ${selectedInterests.join(", ")}. Inclua sugestões de atividades, alimentação e hospedagem para cada dia.`;

        try {
            // Substitua esta URL pela URL da sua API Flask
            const response = await fetch("/api/generate_itinerary", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ prompt: prompt }),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || "Erro ao gerar roteiro.");
            }

            const data = await response.json();
            itineraryContent.innerHTML = data.itinerary.replace(/\n/g, '<br>');
            resultsDiv.style.display = "block";

        } catch (error) {
            console.error("Erro na requisição da API:", error);
            // Fallback: Exibir um roteiro de exemplo se a API falhar
            itineraryContent.innerHTML = `
                <h4>Ops! Houve um problema ao gerar seu roteiro.</h4>
                <p>Mas não se preocupe! Aqui está um exemplo de roteiro para você se inspirar:</p>
                <h4>Roteiro de Exemplo: Paris, França (5 dias)</h4>
                
                <h4>Dia 1: Chegada e Charme Parisiense</h4>
                <ul>
                    <li>Manhã: Chegada em Paris, check-in no hotel (sugestão: Le Littré, perto de Montparnasse).</li>
                    <li>Tarde: Caminhada pelos Jardins de Luxemburgo, seguido de um café em Saint-Germain-des-Prés.</li>
                    <li>Noite: Jantar em um bistrô tradicional e passeio noturno pela Île de la Cité, admirando a Catedral de Notre-Dame.</li>
                </ul>

                <h4>Dia 2: Arte e Vistas Panorâmicas</h4>
                <ul>
                    <li>Manhã: Visita ao Museu do Louvre (foco na Mona Lisa e Vênus de Milo).</li>
                    <li>Almoço: Piquenique às margens do Sena ou almoço rápido em um café próximo.</li>
                    <li>Tarde: Subida à Torre Eiffel para vistas espetaculares.</li>
                    <li>Noite: Jantar em Montmartre e visita à Basílica de Sacré-Cœur.</li>
                </ul>

                <h4>Dia 3: História e Compras</h4>
                <ul>
                    <li>Manhã: Visita ao Palácio de Versalhes (reservar ingressos com antecedência).</li>
                    <li>Tarde: Retorno a Paris e tempo livre para compras nas Galerias Lafayette ou Champs-Élysées.</li>
                    <li>Noite: Espetáculo de cabaré no Moulin Rouge (opcional, reservar com antecedência).</li>
                </ul>

                <h4>Dia 4: Cultura e Gastronomia</h4>
                <ul>
                    <li>Manhã: Exploração do bairro Le Marais, com suas ruas charmosas e boutiques. Visita ao Centro Pompidou (opcional).</li>
                    <li>Almoço: Experimentar crepes ou falafel no Marais.</li>
                    <li>Tarde: Passeio de barco pelo Rio Sena.</li>
                    <li>Noite: Jantar em um restaurante com estrela Michelin (se o orçamento permitir) ou em um restaurante aconchegante no Quartier Latin.</li>
                </ul>

                <h4>Dia 5: Despedida de Paris</h4>
                <ul>
                    <li>Manhã: Visita ao Museu d'Orsay (arte impressionista) ou ao Arco do Triunfo.</li>
                    <li>Almoço: Última refeição parisiense.</li>
                    <li>Tarde: Compras de última hora ou visita a um mercado local.</li>
                    <li>Noite: Partida de Paris.</li>
                </ul>
            `;
            resultsDiv.style.display = "block";
        } finally {
            loadingDiv.style.display = "none";
        }
    });
});


