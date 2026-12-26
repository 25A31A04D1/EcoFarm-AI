async function askAI() {
    const question = document.getElementById("question").value;
    const language = document.getElementById("language").value;
    const crop = document.getElementById("crop").value;
    const symptoms = document.getElementById("symptoms").value;
    const location = document.getElementById("location").value;
    const soilType = document.getElementById("soilType").value;
    const soilPH = document.getElementById("soilPH").value;
    const soilDetails = document.getElementById("soilDetails").value;
    const waterSource = document.getElementById("waterSource").value;
    const irrigation = document.getElementById("irrigation").value;
    const waterProblem = document.getElementById("waterProblem").value;
    const result = document.getElementById("result");

    if (!question.trim()) {
        result.innerText = "Please enter your farming question.";
        return;
    }

    result.innerText = "EcoFarm AI is thinking...";

    try {
        const response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                language: language,
                crop: crop,
                symptoms: symptoms,
                location: location,
                soil_type: soilType,
                soil_ph: soilPH,
                soil_details: soilDetails,
                water_source: waterSource,
                irrigation: irrigation,
                water_problem: waterProblem
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

       result.innerHTML = `
    <h3>🌱 EcoFarm AI Answer</h3>
    <p>${data.answer.replace(/\n/g, "<br>")}</p>
    <p><strong>Experimental answer - not independently verified.</strong></p>
    <h3>📊 Knowledge Base Status</h3>
    <p>Version: ${data.knowledge_base_version}</p>
    <p>Total Topics: ${data.total_knowledge_topics}</p>
    <p>Matched Sources: ${data.matched_sources}</p>
    <h3>📚 Knowledge Sources</h3>
    ${
        data.sources && data.sources.length > 0
        ? data.sources.map(source => `
            <p>
                <strong>${source.topic}</strong><br>
                ${source.source}<br>
                <a href="${source.source_url}" target="_blank" rel="noopener noreferrer">
                    View Source
                </a>
            </p>
        `).join("")
        : "No matching knowledge sources found."
    }
`;
    } catch (error) {
        result.innerText = "Error: " + error.message;
    }
}

async function learnTopic() {
    const topic = document.getElementById("learningTopic").value;
    const language = document.getElementById("language").value;
    const result = document.getElementById("learningResult");

    if (!topic) {
        result.innerText = "Please select a learning topic.";
        return;
    }

    result.innerText = "Preparing your farming lesson...";

    try {
        const response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: "Teach me about " + topic +
                    " in a beginner-friendly lesson with practical examples.",
                language: language
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        result.innerText = data.answer +
            "\n\nExperimental lesson - verify with trusted agricultural sources.";

    } catch (error) {
        result.innerText = "Error: " + error.message;
    }
}