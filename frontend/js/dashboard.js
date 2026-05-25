document.addEventListener("DOMContentLoaded", async () => {
    const ids = ["stat-reservas", "stat-activas", "stat-espacios", "stat-disponibles", "stat-usuarios"];
    ids.forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerHTML = '<div class="skeleton" style="height:36px;width:80px"></div>';
    });

    try {
        const [reservas, activas, espacios, disponibles, usuarios] = await Promise.all([
            API.get("/reservas/"),
            API.get("/reservas/activas"),
            API.get("/espacios/"),
            API.get("/espacios/disponibles"),
            API.get("/usuarios/"),
        ]);
        document.getElementById("stat-reservas").textContent = reservas.length;
        document.getElementById("stat-activas").textContent = activas.length;
        document.getElementById("stat-espacios").textContent = espacios.length;
        document.getElementById("stat-disponibles").textContent = disponibles.length;
        document.getElementById("stat-usuarios").textContent = usuarios.length;
    } catch (e) {
        mostrarToast("Error al cargar estadísticas: " + e.message, "error");
        ids.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.textContent = "—";
        });
    }
});
