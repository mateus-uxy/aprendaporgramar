document.addEventListener("DOMContentLoaded", async () => {
    if (!api.getToken()) { window.location.href = 'index.html'; return; }

    // Check if user is admin
    try {
        const user = await api.getMe();
        if (!user || !user.is_admin) {
            window.location.href = 'dashboard.html';
            return;
        }
    } catch (err) {
        window.location.href = 'dashboard.html';
        return;
    }

    loadAdminStats();
    loadAdminModules();
    loadAdminUsers();
    loadAdminCertificates(); // Initial load

    // Auto-init for new modals/forms
    initAdminForms();
});

function initAdminForms() {
    const upgradeForm = document.getElementById("upgradeForm");
    if (upgradeForm) {
        upgradeForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const userId = document.getElementById("upgradeUserId").value;
            const tier = document.getElementById("upgradeTier").value;
            const days = document.getElementById("upgradeDays").value;

            try {
                await api.upgradeUser(userId, tier, days);
                alert("Plano atualizado com sucesso!");
                document.getElementById("upgradeModal").classList.add("hidden");
                loadAdminUsers();
                loadAdminStats();
            } catch (err) {
                alert("Erro ao atualizar plano: " + err.message);
            }
        });
    }

    const moduleForm = document.getElementById("moduleForm");
    if (moduleForm) {
        moduleForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const title = document.getElementById("modName").value;
            const description = document.getElementById("modDesc").value;

            try {
                await api.post("/admin/modules", { title, abbreviation: "PY", description, order: 99, is_premium: true, required_tier: "pro" });
                alert("Trilha forjada com sucesso!");
                document.getElementById('moduleModal').classList.add('hidden');
                loadAdminModules();
            } catch (err) {
                alert("Erro ao criar trilha: " + err.message);
            }
        });
    }

    const editModuleForm = document.getElementById("editModuleForm");
    if (editModuleForm) {
        editModuleForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const id = document.getElementById("editModId").value;
            const title = document.getElementById("editModName").value;
            const description = document.getElementById("editModDesc").value;
            const abbreviation = document.getElementById("editModAbbr").value;
            const required_tier = document.getElementById("editModTier").value;

            try {
                await api.updateModule(id, { title, description, abbreviation, required_tier, is_premium: required_tier !== 'free', order: 0 });
                alert("Trilha atualizada com sucesso!");
                document.getElementById('editModuleModal').classList.add('hidden');
                loadAdminModules();
            } catch (err) {
                alert("Erro ao atualizar trilha: " + err.message);
            }
        });
    }
}

function switchTab(tab) {
    const secModules = document.getElementById("section-modules");
    const secUsers = document.getElementById("section-users");
    const secCerts = document.getElementById("section-certificates");

    const tabModules = document.getElementById("tab-modules");
    const tabUsers = document.getElementById("tab-users");
    const tabCerts = document.getElementById("tab-certificates");

    // Hide all
    if (secModules) secModules.classList.add("hidden");
    if (secUsers) secUsers.classList.add("hidden");
    if (secCerts) secCerts.classList.add("hidden");

    // Reset styles
    [tabModules, tabUsers, tabCerts].forEach(t => {
        if (t) t.className = "flex items-center gap-5 p-5 rounded-2xl transition-all cursor-pointer font-black text-sm tracking-tight border border-transparent text-zinc-600 hover:text-white hover:bg-zinc-900/50 group";
    });

    const activeStyle = "flex items-center gap-5 p-5 rounded-2xl transition-all cursor-pointer font-black text-sm tracking-tight border border-primary/10 bg-primary/10 text-primary shadow-[0_10px_30px_rgba(19,127,236,0.1)] group";

    if (tab === 'modules') {
        if (secModules) secModules.classList.remove("hidden");
        if (tabModules) tabModules.className = activeStyle;
    } else if (tab === 'users') {
        if (secUsers) secUsers.classList.remove("hidden");
        if (tabUsers) tabUsers.className = activeStyle;
    } else if (tab === 'certificates') {
        if (secCerts) secCerts.classList.remove("hidden");
        if (tabCerts) tabCerts.className = activeStyle;
        loadAdminCertificates();
    }
}

async function loadAdminStats() {
    try {
        const stats = await api.get("/admin/stats");
        if (document.getElementById("totalUsersStat")) document.getElementById("totalUsersStat").textContent = stats.total_users || 0;
        if (document.getElementById("totalLessonsStat")) document.getElementById("totalLessonsStat").textContent = stats.total_lessons || 0;
    } catch (err) {
        console.error("Erro ao carregar stats:", err);
    }
}

async function loadAdminModules() {
    try {
        const modules = await api.get("/modules");
        if (window.renderModules) window.renderModules(modules);
    } catch (err) {
        console.error("Erro ao carregar módulos:", err);
    }
}

async function loadAdminUsers() {
    try {
        const users = await api.getUsers();
        const list = document.getElementById("adminUsersList");
        if (!list) return;

        list.innerHTML = "";
        users.forEach(user => {
            const row = document.createElement("tr");
            row.className = "border-b border-zinc-900/50 hover:bg-zinc-900/20 transition-colors";

            const tierStr = user.subscription_tier.value || user.subscription_tier;
            const tierColor = tierStr.toLowerCase() === 'premium' ? 'text-amber-500' : (tierStr.toLowerCase() === 'pro' ? 'text-primary' : 'text-zinc-500');
            const adminBadge = user.is_admin ? '<span class="ml-2 text-[8px] bg-red-500/20 text-red-500 px-1.5 py-0.5 rounded">ADMIN</span>' : '';

            row.innerHTML = `
                <td class="p-6">
                    <div class="flex flex-col">
                        <span class="text-sm font-bold text-white">${user.email} ${adminBadge}</span>
                        <span class="text-[10px] text-zinc-600 uppercase">ID: ${user.id}</span>
                    </div>
                </td>
                <td class="p-6">
                    <div class="flex flex-col">
                        <span class="text-sm text-zinc-300 font-medium">${user.full_name || '---'}</span>
                        <span class="text-[10px] text-zinc-600 font-mono">${user.cpf || '---'}</span>
                    </div>
                </td>
                <td class="p-6">
                    <span class="text-[10px] font-black uppercase tracking-widest ${tierColor}">${tierStr}</span>
                </td>
                <td class="p-6">
                    <div class="flex items-center gap-3">
                        <span class="text-sm font-black text-white">${user.xp} XP</span>
                        <span class="text-zinc-700">|</span>
                        <span class="text-[10px] font-bold text-zinc-500 italic">${user.streak} DIAS</span>
                    </div>
                </td>
                <td class="p-6 text-right">
                    <div class="flex justify-end gap-2">
                        <button onclick="openUpgradeModal(${user.id}, '${tierStr}')" class="h-10 px-4 rounded-xl bg-zinc-900 border border-zinc-800 text-zinc-400 hover:text-white hover:border-zinc-700 text-[10px] font-black uppercase tracking-widest transition-all">Definir Plano</button>
                        <button onclick="toggleAdmin(${user.id})" class="h-10 px-4 rounded-xl bg-zinc-900 border border-zinc-800 text-zinc-600 hover:text-red-500 text-[10px] font-black uppercase tracking-widest transition-all">ADM</button>
                    </div>
                </td>
            `;
            list.appendChild(row);
        });
    } catch (err) {
        console.error("Erro ao carregar alunos:", err);
    }
}

async function loadAdminCertificates() {
    try {
        const certificates = await api.getCertificatesAdmin();
        const list = document.getElementById("adminCertificatesList");
        if (!list) return;

        list.innerHTML = "";
        if (certificates.length === 0) {
            list.innerHTML = `<tr><td colspan="4" class="p-20 text-center text-zinc-700 font-bold uppercase tracking-widest">Nenhuma solicitação encontrada.</td></tr>`;
            return;
        }

        certificates.forEach(cert => {
            const row = document.createElement("tr");
            row.className = "border-b border-zinc-900/50 hover:bg-zinc-900/20 transition-colors";

            const dateStr = new Date(cert.requested_at).toLocaleDateString('pt-BR');

            let statusBadge = '';
            if (cert.status === 'approved') {
                statusBadge = '<span class="px-2 py-0.5 rounded text-[8px] bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 font-black uppercase">APROVADO</span>';
            } else if (cert.status === 'denied') {
                statusBadge = '<span class="px-2 py-0.5 rounded text-[8px] bg-red-500/10 text-red-500 border border-red-500/20 font-black uppercase">RECUSADO</span>';
            } else {
                statusBadge = '<span class="px-2 py-0.5 rounded text-[8px] bg-amber-500/10 text-amber-500 border border-amber-500/20 font-black uppercase italic">PENDENTE</span>';
            }

            row.innerHTML = `
                <td class="p-6">
                    <div class="flex flex-col">
                        <span class="text-sm font-bold text-white flex items-center gap-2">${cert.user_email} ${statusBadge}</span>
                        <span class="text-[10px] text-primary uppercase font-black">${cert.module_title}</span>
                    </div>
                </td>
                <td class="p-6">
                    <div class="flex flex-col">
                        <span class="text-sm text-zinc-300 font-medium">${cert.full_name || '---'}</span>
                        <span class="text-[10px] text-zinc-600 font-mono">${cert.cpf || '---'}</span>
                    </div>
                </td>
                <td class="p-6">
                    <span class="text-xs font-bold text-zinc-500">${dateStr}</span>
                </td>
                <td class="p-6 text-right">
                    <div class="flex justify-end gap-2">
                        ${cert.status === 'pending' ? `
                            <button onclick="approveCert(${cert.id}, true)" class="h-10 px-4 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-500 hover:bg-emerald-500 hover:text-white text-[10px] font-black uppercase tracking-widest transition-all">Aprovar</button>
                            <button onclick="approveCert(${cert.id}, false)" class="h-10 px-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-500 hover:bg-red-500 hover:text-white text-[10px] font-black uppercase tracking-widest transition-all">Recusar</button>
                        ` : `
                            <span class="text-[10px] font-black uppercase text-zinc-600 tracking-widest px-4 italic">Processado</span>
                        `}
                    </div>
                </td>
            `;
            list.appendChild(row);
        });
    } catch (err) {
        console.error("Erro ao carregar certificados:", err);
    }
}

async function approveCert(id, approve) {
    if (!confirm(approve ? "Deseja permitir a emissão deste certificado?" : "Deseja recusar esta solicitação?")) return;
    try {
        await api.approveCertificate(id, approve);
        alert(approve ? "Certificado aprovado com sucesso!" : "Solicitação recusada.");
        loadAdminCertificates();
    } catch (err) {
        alert("Erro: " + err.message);
    }
}

// Global exposure for HTML onclicks
window.switchTab = switchTab;
window.openUpgradeModal = openUpgradeModal;
window.toggleAdmin = toggleAdmin;
window.openEditModal = openEditModal;
window.approveCert = approveCert;
window.deleteMod = async (id) => {
    if (!confirm("Excluir trilha permanentemente?")) return;
    try { await api.post(`/admin/modules/${id}/delete`); loadAdminModules(); } catch (err) { alert(err.message); }
};
window.editMod = (id) => alert("Redirecionando para editor de conteúdo...");
