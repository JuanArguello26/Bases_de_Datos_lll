let espacios = [];
let editandoId = null;
let eliminarId = null;

document.addEventListener("DOMContentLoaded", cargarEspacios);

// ===== LOADING =====

function mostrarLoading(active) {
    const tbody = document.getElementById("tabla-body");
    if (active) {
        tbody.innerHTML = `<tr><td colspan="5"><div class="loading">Cargando espacios</div></td></tr>`;
    }
}

// ===== CRUD =====

async function cargarEspacios() {
    mostrarLoading(true);
    try {
        espacios = await API.get("/espacios/");
        renderTabla();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

async function cargarDisponibles() {
    mostrarLoading(true);
    try {
        espacios = await API.get("/espacios/disponibles");
        renderTabla();
        mostrarToast(`Mostrando ${espacios.length} espacio(s) disponible(s)`, "info");
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

function renderTabla() {
    const tbody = document.getElementById("tabla-body");
    if (!espacios || espacios.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="5">
                    <div class="empty-state">
                        <div class="empty-icon">🏛️</div>
                        <h3>No hay espacios registrados</h3>
                        <p>Crea un nuevo espacio usando el botón "Nuevo Espacio".</p>
                    </div>
                </td>
            </tr>`;
        return;
    }
    tbody.innerHTML = espacios.map(e => {
        const id = obtenerId(e);
        return `
            <tr>
                <td><strong>${e.nombre}</strong></td>
                <td>${e.ubicacion}</td>
                <td>${e.capacidad}</td>
                <td><span class="badge ${e.disponible ? "activa" : "finalizada"}">${e.disponible ? "Sí" : "No"}</span></td>
                <td>
                    <button class="btn btn-outline btn-sm" onclick="abrirModal('${id}')">Editar</button>
                    <button class="btn btn-danger btn-sm" onclick="preguntarEliminar('${id}')">Eliminar</button>
                </td>
            </tr>`;
    }).join("");
}

// ===== MODAL =====

function abrirModal(id) {
    editandoId = id || null;
    document.getElementById("modal-titulo").textContent = id ? "Editar Espacio" : "Nuevo Espacio";

    if (id) {
        const e = espacios.find(e => obtenerId(e) === id);
        if (e) {
            document.getElementById("form-nombre").value = e.nombre || "";
            document.getElementById("form-ubicacion").value = e.ubicacion || "";
            document.getElementById("form-capacidad").value = e.capacidad || "";
            document.getElementById("form-disponible").checked = e.disponible !== false;
        }
    } else {
        document.getElementById("form-nombre").value = "";
        document.getElementById("form-ubicacion").value = "";
        document.getElementById("form-capacidad").value = "";
        document.getElementById("form-disponible").checked = true;
    }

    document.getElementById("modal-espacio").classList.add("active");
}

function cerrarModal() {
    document.getElementById("modal-espacio").classList.remove("active");
    editandoId = null;
}

async function guardarEspacio() {
    const nombre = document.getElementById("form-nombre").value.trim();
    const ubicacion = document.getElementById("form-ubicacion").value.trim();
    const capacidad = parseInt(document.getElementById("form-capacidad").value, 10);
    const disponible = document.getElementById("form-disponible").checked;

    if (!nombre || !ubicacion || !capacidad) {
        mostrarToast("Nombre, ubicación y capacidad son obligatorios", "error");
        return;
    }

    if (capacidad < 1) {
        mostrarToast("La capacidad debe ser al menos 1", "error");
        return;
    }

    const body = { nombre, ubicacion, capacidad, disponible };

    document.getElementById("btn-guardar").disabled = true;
    document.getElementById("btn-guardar").textContent = "Guardando...";

    try {
        if (editandoId) {
            await API.put(`/espacios/${editandoId}`, body);
            mostrarToast("Espacio actualizado correctamente", "success");
        } else {
            await API.post("/espacios/", body);
            mostrarToast("Espacio creado correctamente", "success");
        }
        cerrarModal();
        await cargarEspacios();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        document.getElementById("btn-guardar").disabled = false;
        document.getElementById("btn-guardar").textContent = "Guardar";
    }
}

// ===== ELIMINAR =====

function preguntarEliminar(id) {
    eliminarId = id;
    document.getElementById("confirm-mensaje").textContent =
        "¿Estás seguro de eliminar este espacio? Esta acción no se puede deshacer.";
    document.getElementById("confirm-eliminar").classList.add("active");
}

function cerrarConfirm() {
    document.getElementById("confirm-eliminar").classList.remove("active");
    eliminarId = null;
}

async function confirmarEliminar() {
    if (!eliminarId) return;
    document.getElementById("btn-confirm-eliminar").disabled = true;
    try {
        await API.delete(`/espacios/${eliminarId}`);
        mostrarToast("Espacio eliminado correctamente", "success");
        cerrarConfirm();
        await cargarEspacios();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        document.getElementById("btn-confirm-eliminar").disabled = false;
        eliminarId = null;
    }
}
