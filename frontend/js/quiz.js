// Logic for quiz handling
document.addEventListener("DOMContentLoaded", async () => {
    const urlParams = new URLSearchParams(window.location.search);
    const quizId = urlParams.get('id');
    if (quizId) {
        loadQuiz(quizId);
    }
});

async function loadQuiz(id) {
    try {
        const quiz = await api.get(`/quizzes/${id}`);
        document.getElementById("quizTitle").textContent = quiz.title;
        const container = document.getElementById("questionsContainer");
        container.innerHTML = "";

        quiz.questions.forEach((q, idx) => {
            const options = JSON.parse(q.options);
            const qEl = document.createElement("div");
            qEl.className = "question-block block-glass";
            qEl.innerHTML = `
                <p><strong>${idx + 1}. ${q.text}</strong></p>
                <div class="options-grid">
                    ${options.map((opt, i) => `
                        <label class="option-item">
                            <input type="radio" name="q${q.id}" value="${i}">
                            ${opt}
                        </label>
                    `).join('')}
                </div>
            `;
            container.appendChild(qEl);
        });
    } catch (err) {
        console.error("Erro ao carregar quiz:", err);
    }
}

async function submitQuiz() {
    const urlParams = new URLSearchParams(window.location.search);
    const quizId = urlParams.get('id');
    const answers = {};
    const inputs = document.querySelectorAll('input[type="radio"]:checked');
    inputs.forEach(input => {
        const qId = input.name.replace('q', '');
        answers[qId] = parseInt(input.value);
    });

    try {
        const res = await api.post(`/quizzes/${quizId}/submit`, { answers });
        alert(`Quiz finalizado! Você ganhou ${res.xp_gained} XP.`);
        window.location.href = "dashboard.html";
    } catch (err) {
        alert("Erro ao enviar quiz.");
    }
}
