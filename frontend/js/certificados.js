let currentUser = null;
let currentCerts = [];

document.addEventListener("DOMContentLoaded", () => {
    initCertificates();
    setupForms();
});

async function initCertificates() {
    const token = localStorage.getItem("token");
    if (!token) {
        window.location.href = "index.html";
        return;
    }

    try {
        // Fetch User Data for Header
        currentUser = await api.getMe();
        if (currentUser) {
            document.getElementById("userXp").textContent = (currentUser.xp || 0) + " XP";
            updateMestriaLevel(currentUser.xp);

            if (currentUser.is_admin) {
                document.getElementById("adminLink")?.classList.remove("hidden");
            }
        }

        // Fetch Certificates Data
        currentCerts = await api.getCertificates();
        renderCertificates(currentCerts);

    } catch (err) {
        console.error("Erro ao carregar certificados:", err);
    }
}

function updateMestriaLevel(xp) {
    const rankTitle = document.getElementById("rankTitle");
    if (xp > 5000) rankTitle.textContent = "Mestre Forjador";
    else if (xp > 2000) rankTitle.textContent = "Artesão Sênior";
    else if (xp > 500) rankTitle.textContent = "Aprendiz Esforçado";
    else rankTitle.textContent = "Iniciado";
}

function renderCertificates(certs) {
    const completedList = document.getElementById("completedList");
    const progressList = document.getElementById("progressList");
    const completedSection = document.getElementById("completedSection");

    // Clear lists
    completedList.innerHTML = "";
    progressList.innerHTML = "";

    const completedTemplate = document.getElementById("completedTemplate");
    const progressTemplate = document.getElementById("progressTemplate");

    let completedCount = 0;
    let inProgressCount = 0;

    certs.forEach(cert => {
        if (cert.is_completed) {
            completedCount++;
            const clone = completedTemplate.content.cloneNode(true);

            clone.querySelectorAll(".module-name").forEach(el => el.textContent = cert.module_title);

            const viewBtn = clone.querySelector(".view-details-btn");
            const statusLabel = clone.querySelector(".cert-status-label");

            if (cert.status === "approved") {
                statusLabel.textContent = "Mestria Alcançada (Aprovado)";
                statusLabel.className = "text-[10px] font-black text-emerald-500 uppercase tracking-widest mt-1";
                viewBtn.textContent = "Visualizar Certificado";
                viewBtn.onclick = () => showCertificateViewer(cert);

                // Enable direct download from card
                const directDownloadBtn = clone.querySelector(".download-cert-btn");
                if (directDownloadBtn) {
                    directDownloadBtn.onclick = (e) => {
                        showCertificateViewer(cert);
                        setTimeout(() => downloadCertificate(e), 500);
                    };
                }
            } else if (cert.status === "pending") {
                statusLabel.textContent = "Aguardando Aprovação do Adm";
                statusLabel.className = "text-[10px] font-black text-amber-500 uppercase tracking-widest mt-1";
                viewBtn.textContent = "Em Processamento...";
                viewBtn.disabled = true;
                viewBtn.className += " opacity-50 cursor-not-allowed";
            } else if (cert.status === "denied") {
                statusLabel.textContent = "Emissão Recusada - Fale com Suporte";
                statusLabel.className = "text-[10px] font-black text-red-500 uppercase tracking-widest mt-1";
                viewBtn.textContent = "Solicitar Novamente";
                viewBtn.onclick = () => openCertificate(cert);
            } else {
                statusLabel.textContent = "Pendente de Emissão";
                statusLabel.className = "text-[10px] font-black text-zinc-500 uppercase tracking-widest mt-1";
                viewBtn.textContent = "Emitir Certificado";
                viewBtn.onclick = () => openCertificate(cert);
            }

            completedList.appendChild(clone);
        } else {
            inProgressCount++;
            const clone = progressTemplate.content.cloneNode(true);

            clone.querySelector(".module-name").textContent = cert.module_title;
            clone.querySelector(".progress-text").textContent = cert.progress + "%";
            clone.querySelector(".progress-bar").style.width = cert.progress + "%";

            const iconEl = clone.querySelector(".module-icon span");
            if (cert.abbreviation === "INT") iconEl.textContent = "menu_book";
            else if (cert.abbreviation === "PY") iconEl.textContent = "terminal";
            else if (cert.abbreviation === "JV") iconEl.textContent = "coffee";
            else if (cert.abbreviation === "LU") iconEl.textContent = "vibration";

            clone.querySelector(".continue-btn").onclick = () => {
                window.location.href = `dashboard.html#trilhas-sessao`;
            };

            progressList.appendChild(clone);
        }
    });

    document.getElementById("completedCount").textContent = completedCount;
    document.getElementById("inProgressCount").textContent = inProgressCount;

    if (completedCount > 0) {
        completedSection.classList.remove("hidden");
    }
}

let pendingCert = null;

function openCertificate(cert) {
    if (!currentUser.full_name || !currentUser.cpf) {
        pendingCert = cert;
        document.getElementById("identityModal").classList.remove("hidden");
    } else {
        requestApproval(cert);
    }
}

async function requestApproval(cert) {
    try {
        const response = await api.requestCertificate(cert.module_id);
        alert("Solicitação enviada com sucesso! O administrador irá revisar seus dados em breve.");
        location.reload();
    } catch (err) {
        alert("Erro ao solicitar certificado: " + (err.detail || "Tente novamente mais tarde."));
    }
}

function showCertificateViewer(cert) {
    // Hide all templates first
    document.querySelectorAll('.cert-template').forEach(t => {
        t.classList.add('hidden');
        t.classList.remove('flex');
    });

    let activeTemplateId = "template-py";

    if (cert.abbreviation === "JV") {
        activeTemplateId = "template-jv";
    } else if (cert.abbreviation === "LU") {
        activeTemplateId = "template-lu";
    }

    const activeTemplate = document.getElementById(activeTemplateId);
    activeTemplate.classList.remove("hidden");
    activeTemplate.classList.add("flex");

    // Fill data within the active template
    const nameEl = activeTemplate.querySelector('.cert-student-name');
    if (nameEl) nameEl.textContent = currentUser.full_name;

    const moduleEl = activeTemplate.querySelector('.cert-module-name');
    if (moduleEl) moduleEl.textContent = cert.abbreviation + ": " + cert.module_title.toUpperCase();

    const idEl = activeTemplate.querySelector('.cert-document-id');
    if (idEl) {
        // Exibe o CPF completo original ou recuperado
        idEl.textContent = "CPF: " + (currentUser.cpf || cert.cpf || "000.000.000-00");
    }

    const dateEl = activeTemplate.querySelector('.cert-date');
    if (dateEl) {
        const d = new Date();
        if (cert.abbreviation === "JV") {
            dateEl.textContent = `${d.getFullYear()}.${String(d.getMonth() + 1).padStart(2, '0')}.${String(d.getDate()).padStart(2, '0')}`;
        } else if (cert.abbreviation === "PY") {
            const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
            dateEl.textContent = `${months[d.getMonth()]} ${String(d.getDate()).padStart(2, '0')}, ${d.getFullYear()}`;
        } else {
            dateEl.textContent = `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}/${d.getFullYear()}`;
        }
    }

    document.getElementById("viewerModal").classList.remove("hidden");
}

function setupForms() {
    const form = document.getElementById("identityForm");
    if (!form) return;

    form.onsubmit = async (e) => {
        e.preventDefault();
        const name = document.getElementById("inputName").value;
        const cpf = document.getElementById("inputCpf").value;

        try {
            const updatedUser = await api.updateIdentity(name, cpf);
            currentUser = updatedUser;
            closeIdentityModal();

            if (pendingCert) {
                requestApproval(pendingCert);
                pendingCert = null;
            }
        } catch (err) {
            alert("Erro ao salvar identidade. Verifique os dados.");
        }
    };
}

function closeIdentityModal() {
    document.getElementById("identityModal").classList.add("hidden");
}

async function downloadCertificate(e) {
    const wrapper = document.getElementById("cert-wrapper");
    if (!wrapper) return;

    // Handle event or fallback to any button inside viewer if no event provided
    const btn = (e && e.currentTarget) ? e.currentTarget : document.querySelector("#viewerModal button[onclick*='downloadCertificate']");

    const originalText = btn ? btn.innerHTML : "";
    if (btn) {
        btn.innerHTML = '<span class="material-symbols-outlined animate-spin">sync</span> Processando...';
        btn.disabled = true;
    }

    try {
        const canvas = await html2canvas(wrapper, {
            scale: 2, // Higher quality
            useCORS: true,
            logging: false,
            backgroundColor: "#000000" // Fundo preto para as texturas escuras ficarem corretas nas bordas redondas
        });

        const imgData = canvas.toDataURL('image/jpeg', 0.95);
        const { jsPDF } = window.jspdf;
        const pdf = new jsPDF({
            orientation: 'landscape',
            unit: 'px',
            format: [canvas.width, canvas.height]
        });

        pdf.addImage(imgData, 'JPEG', 0, 0, canvas.width, canvas.height);

        let fileName = "Certificado";
        const moduleEls = document.querySelectorAll('.cert-template:not(.hidden) .cert-module-name');
        if (moduleEls.length > 0) {
            fileName = moduleEls[0].textContent.trim().replace(/\s+/g, '_').replace(/[^a-zA-Z0-9_]/g, '');
        }

        pdf.save(`CodeForge_${fileName}.pdf`);

    } catch (err) {
        console.error("Erro ao gerar PDF:", err);
        alert("Erro ao gerar o arquivo. Tente usar a função de impressão do navegador.");
    } finally {
        if (btn) {
            btn.innerHTML = originalText;
            btn.disabled = false;
        }
    }
}

window.downloadCertificate = downloadCertificate;
window.closeViewer = closeViewer;
window.showCertificateViewer = showCertificateViewer;
window.openCertificate = openCertificate;
