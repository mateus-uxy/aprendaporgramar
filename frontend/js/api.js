const API_URL = "/api";

const api = {
    version: "1.5.0",
    init() { console.log("PyLearn API v1.5.0 ready with PUT support"); },
    async get(endpoint) {
        const token = localStorage.getItem("token");
        const res = await fetch(`${API_URL}${endpoint}`, {
            headers: {
                "Authorization": token ? `Bearer ${token}` : ""
            }
        });

        if (res.status === 401) {
            window.location.href = "index.html";
            return;
        }

        const contentType = res.headers.get("content-type");
        if (contentType && contentType.includes("application/json")) {
            return res.json();
        }
        const text = await res.text();
        console.error("Resposta não-JSON da API:", text);
        throw new Error(`Erro do Servidor (${res.status}): ${text.substring(0, 50)}`);
    },

    async post(endpoint, data = null) {
        const token = localStorage.getItem("token");
        const options = {
            method: "POST",
            headers: {
                "Authorization": token ? `Bearer ${token}` : ""
            }
        };

        if (data) {
            options.headers["Content-Type"] = "application/json";
            options.body = JSON.stringify(data);
        }

        const res = await fetch(`${API_URL}${endpoint}`, options);

        const contentType = res.headers.get("content-type");
        if (contentType && contentType.includes("application/json")) {
            return res.json();
        }
        const text = await res.text();
        console.error("Resposta não-JSON da API (POST):", text);
        throw new Error(`Erro do Servidor (${res.status}): ${text.substring(0, 50)}`);
    },

    async put(endpoint, data = null) {
        const token = localStorage.getItem("token");
        const options = {
            method: "PUT",
            headers: {
                "Authorization": token ? `Bearer ${token}` : ""
            }
        };

        if (data) {
            options.headers["Content-Type"] = "application/json";
            options.body = JSON.stringify(data);
        }

        const res = await fetch(`${API_URL}${endpoint}`, options);

        const contentType = res.headers.get("content-type");
        if (contentType && contentType.includes("application/json")) {
            return res.json();
        }
        const text = await res.text();
        console.error("Resposta não-JSON da API (PUT):", text);
        throw new Error(`Erro do Servidor (${res.status}): ${text.substring(0, 50)}`);
    },

    async login(email, password) {
        console.log("Tentando login para:", email);
        const data = await this.post("/login", { email, password });
        if (data.access_token) {
            console.log("Login bem-sucedido!");
            localStorage.setItem("token", data.access_token);
            return true;
        }
        console.error("Falha no login:", data.detail || "Erro desconhecido");
        return false;
    },

    async register(email, password) {
        const data = await this.post("/register", { email, password });
        return data.id ? true : false;
    },

    async getMe() {
        return this.get("/me");
    },

    getToken() {
        return localStorage.getItem("token");
    },

    async getLesson(id) {
        return this.get(`/lessons/${id}`);
    },

    async runCode(lessonId, code) {
        // Envia o código no corpo (JSON Body) conforme o novo schema CodeExecutionRequest
        return this.post(`/lessons/${lessonId}/run`, { code: code });
    },

    async completeProject(projectId, xpReward) {
        // No backend, esperaschemas.ProjectCompleteRequest como JSON body
        return this.post("/projects/complete", { project_id: projectId, xp_reward: xpReward });
    },

    async askMentor(question, code, lessonTitle = "") {
        // No backend, question, code e lessonTitle são query parameters
        return this.post(`/mentor/ask?question=${encodeURIComponent(question)}&code=${encodeURIComponent(code)}&lesson_title=${encodeURIComponent(lessonTitle)}`);
    },

    async createPaymentPreference(tier) {
        // Endpoint no backend é /payments/create
        return this.post("/payments/create", { tier: tier });
    },

    async getUsers() {
        return this.get("/admin/users");
    },

    async upgradeUser(userId, tier, days = 30) {
        return this.put(`/admin/users/${userId}/upgrade?tier=${tier}&days=${days}`);
    },

    async toggleAdmin(userId) {
        return this.put(`/admin/users/${userId}/toggle-admin`);
    },

    async updateModule(moduleId, data) {
        return this.put(`/admin/modules/${moduleId}`, data);
    },

    async getRanking() {
        return this.get("/ranking");
    },

    async getCertificates() {
        return this.get("/certificates");
    },

    async updateIdentity(fullName, cpf) {
        return this.put("/me/identity", { full_name: fullName, cpf: cpf });
    },

    async requestCertificate(moduleId) {
        return this.post(`/certificates/request/${moduleId}`);
    },

    async getCertificatesAdmin(status = null) {
        let url = "/admin/certificates";
        if (status) url += `?status=${status}`;
        return this.get(url);
    },

    async approveCertificate(certId, approve) {
        return this.post("/admin/certificates/approve", { id: certId, approve: approve });
    },

    logout() {
        localStorage.removeItem("token");
        window.location.href = "index.html";
    }
};

window.api = api;
