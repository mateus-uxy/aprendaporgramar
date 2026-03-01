document.addEventListener("DOMContentLoaded", () => {
    initEditor();
});

let currentLessonId = null;

async function initEditor() {
    const urlParams = new URLSearchParams(window.location.search);
    currentLessonId = urlParams.get('lesson');

    if (!currentLessonId) {
        alert("Nenhuma aula selecionada!");
        window.location.href = "dashboard.html";
        return;
    }

    try {
        const lessonId = urlParams.get('lesson');
        const lessonOrder = parseInt(urlParams.get('order') || '1');

        if (!lessonId) {
            window.location.href = 'dashboard.html';
            return;
        }

        // Check if lesson is free (1-5)
        const user = JSON.parse(localStorage.getItem('user') || '{}');
        const isFreeLesson = lessonOrder <= 5;
        const hasAccess = user.tier !== 'free' || isFreeLesson;

        if (!hasAccess && !user.is_admin) {
            // Show payment modal or redirect
            alert('Esta lição faz parte do projeto avançado. Faça o upgrade para continuar construindo seu sistema!');
            window.location.href = 'checkout.html';
            return;
        }

        // Update User XP Header
        const xpTop = document.getElementById("userXpTop");
        if (xpTop) xpTop.textContent = (user.xp || 0) + " XP";

        await loadLesson(currentLessonId);
    } catch (err) {
        console.error("Erro ao inicializar sala de aula:", err);
    }

    // Set up button listeners
    const runBtn = document.getElementById("runBtn");
    if (runBtn) {
        runBtn.addEventListener("click", runCode);
    }

    const completeBtn = document.getElementById("btnComplete");
    if (completeBtn) {
        completeBtn.addEventListener("click", completeLesson);
    }
}

async function loadLesson(id) {
    try {
        const lesson = await api.getLesson(id);
        if (!lesson) throw new Error("Aula não encontrada.");

        // Check for paywall
        if (lesson.is_pro && (!window.user || window.user.subscription_tier === 'free')) {
            // Check real user data
            const user = await api.getMe();
            if (user.subscription_tier === 'free') {
                if (window.showPaywall) window.showPaywall();
                return;
            }
        }

        // Update UI
        if (window.updateLessonUI) {
            window.updateLessonUI(lesson);
        } else {
            // Fallback manual update if window function isn't ready
            document.getElementById('lessonTitle').textContent = lesson.title;
            document.getElementById('lessonTitleTop').textContent = lesson.title;
            let cleanContent = (lesson.content || "").trim();
            // Clean GitHub-style alert markers for a cleaner look
            cleanContent = cleanContent.replace(/>\s\[!(TIP|INFO|IMPORTANT|WARNING|CAUTION)\]/g, "");
            document.getElementById('lessonContent').innerHTML = typeof marked !== 'undefined' ? marked.parse(cleanContent) : cleanContent;

            if (lesson.starter_code && window.editorInstance) {
                window.editorInstance.setValue(lesson.starter_code);
            }
        }

        document.getElementById('lessonCourse').textContent = lesson.module_title || "Trilha PyLearn";

        // Load curriculum sidebar
        loadCurriculum(lesson.module_id);

    } catch (err) {
        console.error("Erro ao carregar aula:", err);
        alert("Erro ao carregar conteúdo da aula.");
    }
}

async function loadCurriculum(moduleId) {
    try {
        const lessons = await api.get(`/modules/${moduleId}/lessons`);
        const list = document.getElementById("curriculumList");
        if (!list) return;

        list.innerHTML = "";
        lessons.forEach(l => {
            const isCurrent = l.id == currentLessonId;
            const item = document.createElement("div");
            item.className = `p-4 rounded-2xl cursor-pointer transition-all border group ${isCurrent ? 'bg-primary/10 border-primary/30 text-white shadow-[0_10px_20px_rgba(19,127,236,0.1)]' : 'border-zinc-900 bg-zinc-950/50 text-zinc-500 hover:border-zinc-700 hover:text-zinc-300'}`;

            item.innerHTML = `
                <div class="flex items-center justify-between">
                    <div class="flex flex-col">
                        <span class="text-[9px] font-black uppercase tracking-tighter ${isCurrent ? 'text-primary' : 'text-zinc-600'} mb-1 italic">${l.module_abbreviation || 'PY'} - Módulo ${moduleId}</span>
                        <span class="text-xs font-black truncate max-w-[180px]">${l.title}</span>
                    </div>
                    ${isCurrent ? '<span class="material-symbols-outlined text-sm text-primary">play_circle</span>' : ''}
                </div>
            `;
            item.onclick = () => {
                window.location.href = `editor.html?lesson=${l.id}`;
            };
            list.appendChild(item);
        });
    } catch (e) {
        console.error("Erro ao carregar currículo", e);
    }
}

async function runCode() {
    const code = window.editorInstance ? window.editorInstance.getValue() : document.getElementById("codeEditor").value;
    const consoleEl = document.getElementById("outputConsole");

    consoleEl.textContent = "> Forjando código...\n";

    try {
        const result = await api.runCode(currentLessonId, code);

        if (result.error) {
            consoleEl.textContent = "❌ ERRO NA FORJA:\n" + result.error;
            consoleEl.className = "whitespace-pre-wrap text-red-500 font-bold";
        } else {
            consoleEl.textContent = result.output || "> A forja silenciou (sem saída).";

            if (result.is_correct) {
                consoleEl.textContent += "\n\n✅ MESTRIA ALCANÇADA! O metal está perfeito.";
                consoleEl.className = "whitespace-pre-wrap text-emerald-400 font-bold bg-emerald-500/5 p-4 rounded-lg border border-emerald-500/20 mt-2";

                // Refresh local XP data
                if (result.xp_awarded > 0) {
                    await refreshUserData();
                }
            } else {
                consoleEl.textContent += "\n\n❌ METAL IMPURO. O resultado não é o esperado pela lição.";
                consoleEl.className = "whitespace-pre-wrap text-amber-500 font-bold bg-amber-500/5 p-4 rounded-lg border border-amber-500/20 mt-2";
            }
        }
    } catch (err) {
        consoleEl.textContent = "> Erro na Forja: " + err.message;
        consoleEl.className = "whitespace-pre-wrap text-red-500";
    }
}

async function completeLesson() {
    try {
        const res = await api.post(`/lessons/${currentLessonId}/complete`);
        if (res.success) {
            // Refresh XP before moving on
            await refreshUserData();

            // Find next lesson
            const lessons = await api.get(`/modules/${res.module_id || 1}/lessons`);
            const currentIndex = lessons.findIndex(l => l.id == currentLessonId);
            if (currentIndex !== -1 && currentIndex < lessons.length - 1) {
                window.location.href = `editor.html?lesson=${lessons[currentIndex + 1].id}`;
            } else {
                alert("Parabéns! Você concluiu esta trilha!");
                window.location.href = "dashboard.html";
            }
        } else {
            alert(res.message || "Você precisa concluir o desafio antes de prosseguir!");
        }
    } catch (err) {
        console.error("Erro ao completar aula:", err);
        alert("Erro ao salvar progresso.");
    }
}

async function refreshUserData() {
    try {
        const user = await api.getMe();
        if (user) {
            localStorage.setItem('user', JSON.stringify(user));
            const xpTop = document.getElementById("userXpTop");
            if (xpTop) xpTop.textContent = (user.xp || 0) + " XP";
        }
    } catch (e) {
        console.error("Erro ao atualizar dados do usuário:", e);
    }
}
