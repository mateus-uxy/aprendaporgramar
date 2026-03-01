document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
});

async function loadDashboard() {
    try {
        const user = await api.get("/me");
        if (user) {
            const emailEl = document.getElementById("userEmailSide");
            if (emailEl) emailEl.textContent = user.email;

            const xpEl = document.getElementById("userXp");
            if (xpEl) xpEl.textContent = user.xp;

            const streakEl = document.getElementById("userStreak");
            if (streakEl) streakEl.textContent = user.streak;

            const streakBadgeEl = document.getElementById("userStreakBadge");
            if (streakBadgeEl) streakBadgeEl.textContent = user.streak;

            // User Name
            const nameEl = document.getElementById('userFirstName');
            if (nameEl) nameEl.textContent = user.email.split('@')[0];

            // Tier / Plan Badge
            const tier = (user.subscription_tier?.value || user.subscription_tier || "free").toLowerCase();
            console.log("DEBUG: User Tier is", tier);

            const badge = document.getElementById('userTierBadge');
            if (badge) {
                badge.textContent = tier.toUpperCase();
                // Dynamic colors for tiers
                if (tier === 'premium') {
                    badge.className = "px-3 py-1 bg-amber-500/10 text-amber-500 border border-amber-500/20 rounded-full text-[10px] font-black tracking-widest";
                } else if (tier === 'pro') {
                    badge.className = "px-3 py-1 bg-primary/10 text-primary border border-primary/20 rounded-full text-[10px] font-black tracking-widest";
                }
            }

            // Hide/Show upsell banner logic - RESTORED & ENHANCED
            const upsell = document.getElementById("upsellBanner");
            if (upsell) {
                upsell.classList.remove("hidden"); // Always show it as requested by user
                const bannerTitle = upsell.querySelector('h2');
                const bannerDesc = upsell.querySelector('p');
                const bannerBtn = document.getElementById('upgradeBtn');

                if (tier === "premium") {
                    if (bannerTitle) bannerTitle.innerHTML = 'Patente <span class="text-amber-500 not-italic">Lendária</span> Ativa';
                    if (bannerDesc) bannerDesc.textContent = "Você atingiu o ápice da Forja. Acesso total vitalício e suporte prioritário garantidos.";
                    if (bannerBtn) {
                        bannerBtn.textContent = "ÁREA DE ELITE";
                        // Reset classes to ensure correct coloring
                        bannerBtn.className = "z-10 bg-amber-600 text-white h-16 md:h-20 px-8 md:px-12 rounded-2xl font-black uppercase tracking-widest text-xs md:text-sm shadow-xl hover:scale-105 transition-transform md:shrink-0";
                        bannerBtn.onclick = () => window.location.href = 'admin.html';
                    }
                    upsell.className = upsell.className.replace('from-primary/20', 'from-amber-500/20');
                } else if (tier === "pro") {
                    if (bannerTitle) bannerTitle.innerHTML = 'Desbloqueie o <span class="text-amber-500 not-italic">Elite</span>';
                    if (bannerDesc) bannerDesc.textContent = "Acesso vitalício, Mentor IA com visão direta de código e suporte prioritário. Torne-se PREMIUM.";
                    if (bannerBtn) bannerBtn.textContent = "UPGRADE PARA PREMIUM";
                    upsell.className = upsell.className.replace('from-primary/20', 'from-amber-500/20');
                } else {
                    if (bannerTitle) bannerTitle.innerHTML = 'Desbloqueie o Poder <span class="text-primary not-italic">Máximo</span>';
                    if (bannerDesc) bannerDesc.textContent = "Módulos PRO, Mentor AI Ilimitado e Certificados Físicos. Sua jornada completa começa aqui.";
                    if (bannerBtn) {
                        bannerBtn.textContent = "QUERO MINHA PATENTE PRO";
                        bannerBtn.onclick = () => window.location.href = 'checkout.html';
                    }
                }
            }

            // Admin Link Visibility
            const adminLink = document.querySelector('a[href="admin.html"]');
            if (adminLink && !user.is_admin) {
                adminLink.classList.add("hidden");
            }
        }

        const modules = await api.get("/modules");
        const modulesList = document.getElementById("modulesList");

        if (!modules || !Array.isArray(modules)) {
            modulesList.innerHTML = "<div class='p-20 text-center text-red-500 font-black uppercase tracking-widest'>Falha ao conectar with the server.</div>";
            return;
        }

        modulesList.innerHTML = "";

        const userTier = (user && user.subscription_tier) ? (user.subscription_tier?.value || user.subscription_tier).toLowerCase() : "free";
        const tierHierarchy = { "free": 0, "pro": 1, "premium": 2 };
        const userLevel = tierHierarchy[userTier] || 0;

        if (modules.length === 0) {
            modulesList.innerHTML = "<div class='p-20 text-center text-zinc-700 font-bold uppercase tracking-widest border border-dashed border-zinc-900 rounded-[3rem]'>Nenhuma trilha disponível no momento.</div>";
        }

        modules.forEach(mod => {
            const reqTier = (mod.required_tier || "free").toLowerCase();
            const reqLevel = tierHierarchy[reqTier] || 0;
            const isLocked = reqLevel > userLevel;

            let badgeText = reqTier.toUpperCase();
            let icon = "";
            let colorTheme = "primary"; // Default Blue
            let colorHex = "rgba(19,127,236,0.5)";

            if (reqTier === 'pro' || reqTier === 'premium') {
                icon = reqTier === 'pro' ? "🚀 " : "💎 ";
                colorTheme = "accent"; // Orange
                colorHex = "rgba(255,107,0,0.5)";
            }

            const modEl = document.createElement("div");
            modEl.className = `group hover:border-${colorTheme}/50 transition-all p-8 md:p-12 flex flex-col md:flex-row items-start md:items-center gap-8 md:gap-12 bg-[#0a0a0a] relative overflow-hidden rounded-[3rem] border border-zinc-900 ${isLocked ? 'opacity-75 grayscale' : ''}`;

            const randomProgress = Math.floor(Math.random() * 100);

            modEl.innerHTML = `
                <div class="absolute top-0 right-0 w-64 h-64 bg-${colorTheme}/5 rounded-full blur-[100px] pointer-events-none group-hover:bg-${colorTheme}/10 transition-colors"></div>

                <div class="w-24 h-24 md:w-32 md:h-32 rounded-[2rem] flex items-center justify-center text-5xl font-black shadow-2xl transition-all group-hover:scale-110 group-hover:rotate-2 z-10 bg-${colorTheme}/20 text-${colorTheme} shadow-${colorTheme}/20 shrink-0 uppercase italic tracking-tighter">
                    ${mod.abbreviation || 'PY'}
                </div>

                <div class="flex-1 space-y-6 z-10 w-full">
                    <div class="space-y-2">
                        <span class="text-[10px] font-black text-zinc-500 uppercase tracking-[0.3em] flex items-center gap-2">
                            ${icon}${badgeText} 
                            ${isLocked ? '<span class="text-red-500 flex items-center gap-1"><span class="material-symbols-outlined text-[10px]">lock</span> BLOQUEADO</span>' : '<span class="text-emerald-500 flex items-center gap-1 active-status">HABILITADA</span>'}
                        </span>
                        <h3 class="text-3xl md:text-4xl font-black tracking-tighter text-white transition-colors group-hover:text-${colorTheme} uppercase italic break-words">${mod.title}</h3>
                        <p class="text-sm text-zinc-400 font-medium max-w-2xl">${mod.description || "Inicie sua jornada nesta trilha épica."}</p>
                    </div>

                    ${!isLocked ? `
                    <div class="space-y-4 max-w-lg">
                        <div class="flex justify-between text-[10px] font-black uppercase tracking-[0.2em] text-zinc-500">
                            <span>Conhecimento Absorvido</span>
                            <span class="text-white">${randomProgress}%</span>
                        </div>
                        <div class="h-2 w-full bg-zinc-900 rounded-full overflow-hidden border border-zinc-800/50 p-[1px]">
                            <div class="h-full rounded-full transition-all duration-1000 bg-${colorTheme} shadow-[0_0_15px_${colorHex}]" style="width: ${randomProgress}%"></div>
                        </div>
                    </div>
                    ` : ''}
                </div>

                <div class="shrink-0 w-full md:w-auto z-10">
                    ${isLocked ? `
                        <button onclick="window.location.href='checkout.html'" class="bg-zinc-800 text-white hover:bg-${colorTheme} hover:text-white rounded-2xl gap-4 h-16 md:h-20 px-8 md:px-10 group-active:scale-95 font-black uppercase tracking-widest text-xs flex items-center transition-all w-full md:w-auto justify-center">
                            Desbloquear PRO <span class="material-symbols-outlined text-lg">lock_open</span>
                        </button>
                    ` : `
                        <button onclick="checkFirstLesson(${mod.id})" class="bg-${colorTheme} text-white rounded-2xl gap-4 h-16 md:h-20 px-8 md:px-10 group-active:scale-95 font-black uppercase tracking-widest text-xs flex items-center transition-all shadow-[0_10px_20px_${colorHex}] hover:shadow-[0_15px_30px_${colorHex}] w-full justify-center">
                            Acessar Forja <span class="material-symbols-outlined text-lg fill-current">play_arrow</span>
                        </button>
                    `}
                </div>
            `;
            modulesList.appendChild(modEl);
        });
    } catch (err) {
        console.error("Erro ao carregar dashboard:", err);
        const modulesList = document.getElementById("modulesList");
        if (modulesList) {
            modulesList.innerHTML = `<div class='p-20 text-center text-red-500 font-black uppercase tracking-widest'>Erro ao carregar trilhas: ${err.message}</div>`;
        }
    }
}

async function checkFirstLesson(moduleId) {
    try {
        const lessons = await api.get(`/modules/${moduleId}/lessons`);
        if (lessons && lessons.length > 0) {
            window.location.href = `editor.html?lesson=${lessons[0].id}`;
        } else {
            alert("Mestre, esta trilha ainda está sendo forjada. Volte em breve!");
        }
    } catch (err) {
        console.error(`Erro ao carregar lições do módulo ${moduleId}:`, err);
        alert("Falha na comunicação com a base de dados.");
    }
}

async function loadRanking() {
    const list = document.getElementById("rankingList");
    if (!list) return;

    list.innerHTML = "<tr><td colspan='3' class='py-10 text-center text-zinc-700 animate-pulse font-black uppercase tracking-widest'>Invocando o conselho...</td></tr>";

    try {
        const users = await api.getRanking();
        list.innerHTML = "";

        users.forEach((user, index) => {
            const isTop3 = index < 3;
            const colors = ["text-amber-500", "text-zinc-300", "text-orange-400"];
            const rankColor = isTop3 ? colors[index] : "text-zinc-600";

            const row = document.createElement("tr");
            row.className = "group border-b border-zinc-900/50 hover:bg-zinc-800/20 transition-all";
            row.innerHTML = `
                <td class="py-5 pl-4 flex items-center gap-4">
                    <span class="text-2xl font-black ${rankColor} italic w-8 text-center">#${index + 1}</span>
                    ${isTop3 ? `<span class="material-symbols-outlined ${rankColor} text-sm">workspace_premium</span>` : ''}
                </td>
                <td class="py-5">
                    <div class="flex flex-col">
                        <span class="text-sm font-bold text-white group-hover:text-primary transition-colors">${user.email.split('@')[0]}</span>
                        <span class="text-[9px] text-zinc-700 font-bold uppercase tracking-widest">${user.subscription_tier.value || user.subscription_tier}</span>
                    </div>
                </td>
                <td class="py-5 text-right pr-4">
                    <span class="text-sm font-black text-white">${user.xp} <span class="text-[10px] text-zinc-600 ml-1">XP</span></span>
                </td>
            `;
            list.appendChild(row);
        });
    } catch (err) {
        list.innerHTML = `<tr><td colspan='3' class='py-10 text-center text-red-500 font-bold uppercase tracking-widest'>Erro ao invocar ranking: ${err.message}</td></tr>`;
    }
}

function openRanking() {
    document.getElementById("rankingModal").classList.remove("hidden");
    loadRanking();
}

function closeRanking() {
    document.getElementById("rankingModal").classList.add("hidden");
}

window.openRanking = openRanking;
window.closeRanking = closeRanking;
window.checkFirstLesson = checkFirstLesson;
