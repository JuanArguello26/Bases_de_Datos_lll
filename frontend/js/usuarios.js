let usuarios = [];
let editandoId = null;
let eliminarId = null;

document.addEventListener("DOMContentLoaded", cargarUsuarios);

// ===== LOADING =====

function mostrarLoading(active) {
    const tbody = document.getElementById("tabla-body");
    if (active) {
        tbody.innerHTML = `<tr><td colspan="4"><div class="loading">Cargando usuarios</div></td></tr>`;
    }
}

// ===== CRUD =====

async function cargarUsuarios() {
    mostrarLoading(true);
    try {
        usuarios = await API.get("/usuarios/");
        renderTabla();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

function renderTabla() {
    const tbody = document.getElementById("tabla-body");
    if (!usuarios || usuarios.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="4">
                    <div class="empty-state">
                        <div class="empty-icon">👥</div>
                        <h3>No hay usuarios registrados</h3>
                        <p>Crea un nuevo usuario usando el botón "Nuevo Usuario".</p>
                    </div>
                </td>
            </tr>`;
        return;
    }
    tbody.innerHTML = usuarios.map(u => {
        const id = obtenerId(u);
        return `
            <tr>
                <td><strong>${u.nombre}</strong></td>
                <td>${u.correo}</td>
                <td>${u.telefono || "—"}</td>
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
    document.getElementById("modal-titulo").textContent = id ? "Editar Usuario" : "Nuevo Usuario";

    if (id) {
        const u = usuarios.find(u => obtenerId(u) === id);
        if (u) {
            document.getElementById("form-nombre").value = u.nombre || "";
            document.getElementById("form-correo").value = u.correo || "";
            document.getElementById("form-telefono").value = u.telefono || "";
        }
    } else {
        document.getElementById("form-nombre").value = "";
        document.getElementById("form-correo").value = "";
        document.getElementById("form-telefono").value = "";
    }

    document.getElementById("modal-usuario").classList.add("active");
}

function cerrarModal() {
    document.getElementById("modal-usuario").classList.remove("active");
    editandoId = null;
}

async function guardarUsuario() {
    const nombre = document.getElementById("form-nombre").value.trim();
    const correo = document.getElementById("form-correo").value.trim();
    const telefono = document.getElementById("form-telefono").value.trim();

    if (!nombre || !correo) {
        mostrarToast("Nombre y correo son obligatorios", "error");
        return;
    }

    const body = { nombre, correo };
    if (telefono) body.telefono = telefono;

    document.getElementById("btn-guardar").disabled = true;
    document.getElementById("btn-guardar").textContent = "Guardando...";

    try {
        if (editandoId) {
            await API.put(`/usuarios/${editandoId}`, body);
            mostrarToast("Usuario actualizado correctamente", "success");
        } else {
            await API.post("/usuarios/", body);
            mostrarToast("Usuario creado correctamente", "success");
        }
        cerrarModal();
        await cargarUsuarios();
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
        "¿Estás seguro de eliminar este usuario? Esta acción no se puede deshacer.";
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
        await API.delete(`/usuarios/${eliminarId}`);
        mostrarToast("Usuario eliminado correctamente", "success");
        cerrarConfirm();
        await cargarUsuarios();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        document.getElementById("btn-confirm-eliminar").disabled = false;
        eliminarId = null;
    }
}
