const API = {
    BASE_URL: "http://localhost:8000/api/v1",

    async request(endpoint, { method = "GET", body = null, headers = {} } = {}) {
        const url = `${this.BASE_URL}${endpoint}`;
        const config = {
            method,
            headers: { "Content-Type": "application/json", ...headers },
        };
        if (body) config.body = JSON.stringify(body);
        try {
            const response = await fetch(url, config);
            let data = null;
            if (response.status !== 204) {
                try {
                    data = await response.json();
                } catch (jsonError) {
                    // If JSON parsing fails, use text or create error object
                    const text = await response.text().catch(() => '');
                    data = { 
                        message: text || `Invalid JSON response from server`,
                        rawText: text
                    };
                }
            }
            
            if (!response.ok) {
                const message = data?.detail || data?.message || data || `Error ${response.status} ${response.statusText}`;
                throw { status: response.status, message, data };
            }
            return data;
        } catch (error) {
            if (error.status) throw error;
            throw { status: 0, message: `Error de conexión: ${error.message}`, data: null };
        }
    },

    get(endpoint) { return this.request(endpoint, { method: "GET" }); },
    post(endpoint, body) { return this.request(endpoint, { method: "POST", body }); },
    put(endpoint, body) { return this.request(endpoint, { method: "PUT", body }); },
    delete(endpoint) { return this.request(endpoint, { method: "DELETE" }); },
};

function obtenerId(item) { return item._id || item.id; }

function formatearFecha(iso) {
    if (!iso) return "";
    return iso.split("T")[0] || iso;
}

function formatearHora(iso) {
    if (!iso) return "";
    return iso.length > 5 ? iso.slice(0, 5) : iso;
}

function mostrarToast(mensaje, tipo = "info") {
    let container = document.getElementById("toast-container");
    if (!container) {
        container = document.createElement("div");
        container.id = "toast-container";
        container.className = "toast-container";
        document.body.appendChild(container);
    }
    const toast = document.createElement("div");
    toast.className = `toast ${tipo}`;
    toast.textContent = mensaje;
    container.appendChild(toast);
    setTimeout(() => {
        toast.style.opacity = "0";
        toast.style.transition = "opacity 0.3s";
        setTimeout(() => toast.remove(), 300);
    }, 3500);
}

document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.getElementById("menu-toggle");
    const sidebar = document.querySelector(".sidebar");
    const overlay = document.getElementById("sidebar-overlay");
    if (toggle && sidebar) {
        toggle.addEventListener("click", () => {
            sidebar.classList.toggle("open");
            if (overlay) overlay.classList.toggle("active");
        });
    }
    if (overlay) {
        overlay.addEventListener("click", () => {
            sidebar.classList.remove("open");
            overlay.classList.remove("active");
        });
    }
    const current = window.location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll(".sidebar-nav a").forEach(a => {
        const href = a.getAttribute("href").split("/").pop();
        if (href === current) a.classList.add("active");
    });
});
