document.addEventListener("DOMContentLoaded", () => {
    // Basic app logic to handle navigation and state
    const token = localStorage.getItem("token");
    const isLoginPage = window.location.pathname.endsWith("index.html") || window.location.pathname === "/";

    if (!token && !isLoginPage) {
        window.location.href = "index.html";
    }

    if (token && isLoginPage) {
        window.location.href = "dashboard.html";
    }

    // Initialize UI components if they exist
    if (document.getElementById("userName")) {
        loadUserData();
    }
});

async function loadUserData() {
    try {
        const user = await api.get("/me");
        if (user) {
            document.querySelectorAll(".user-name").forEach(el => el.textContent = user.email.split('@')[0]);
            document.querySelectorAll(".user-xp").forEach(el => el.textContent = user.xp);
        }
    } catch (err) {
        console.error("Erro ao carregar dados do usuário", err);
    }
}

function openLogin() {
    document.getElementById("authModal").classList.remove("hidden");
    document.getElementById("authTitle").textContent = "Entrar";
    document.getElementById("authSubmitBtn").textContent = "Entrar";
}

function openRegister() {
    document.getElementById("authModal").classList.remove("hidden");
    document.getElementById("authTitle").textContent = "Registrar";
    document.getElementById("authSubmitBtn").textContent = "Criar Conta";
}

function closeAuthModal() {
    document.getElementById("authModal").classList.add("hidden");
}

async function handleAuth(event) {
    event.preventDefault();
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const isLogin = document.getElementById("authTitle").textContent === "Entrar";

    try {
        if (isLogin) {
            const success = await api.login(email, password);
            if (success) window.location.href = "dashboard.html";
            else alert("Erro no login. Verifique seus dados.");
        } else {
            const success = await api.register(email, password);
            if (success) {
                alert("Conta criada! Agora faça login.");
                openLogin();
            } else {
                alert("Erro no registro.");
            }
        }
    } catch (err) {
        console.error("Erro detalhado:", err);
        alert("Erro Inesperado: " + err.message);
    }
}
