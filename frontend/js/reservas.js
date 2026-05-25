let reservas = [];
let usuarios = [];
let espacios = [];
let editandoId = null;
let eliminarId = null;

document.addEventListener("DOMContentLoaded", async () => {
    await Promise.all([cargarUsuarios(), cargarEspacios()]);
    await cargarReservas();
});

function obtenerNombrePorId(array, id) {
    const item = array.find(item => item._id === id || item.id === id);
    return item ? item.nombre : id;
}

function obtenerNombreUsuario(id) {
    return obtenerNombrePorId(usuarios, id);
}

function obtenerNombreEspacio(id) {
    return obtenerNombrePorId(espacios, id);
}

// ===== CARGAR DATOS =====

async function cargarUsuarios() {
    try {
        usuarios = await API.get("/usuarios/");
        const sel = document.getElementById("form-usuario");
        sel.innerHTML = '<option value="">Seleccionar usuario</option>';
        usuarios.forEach(u => {
            sel.innerHTML += `<option value="${obtenerId(u)}">${u.nombre}</option>`;
        });
    } catch (e) {
        console.error("Error cargando usuarios:", e.message);
    }
}

async function cargarEspacios() {
    try {
        espacios = await API.get("/espacios/");
        const sel = document.getElementById("form-espacio");
        sel.innerHTML = '<option value="">Seleccionar espacio</option>';
        espacios.forEach(e => {
            sel.innerHTML += `<option value="${obtenerId(e)}">${e.nombre} (cap. ${e.capacidad})</option>`;
        });
    } catch (e) {
        console.error("Error cargando espacios:", e.message);
    }
}

async function cargarReservas() {
    mostrarLoading(true);
    try {
        reservas = await API.get("/reservas/");
        renderTabla();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

async function cargarActivas() {
    mostrarLoading(true);
    try {
        reservas = await API.get("/reservas/activas");
        renderTabla();
        mostrarToast(`Mostrando ${reservas.length} reserva(s) activa(s)`, "info");
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

async function cargarPorFecha(fecha) {
    mostrarLoading(true);
    try {
        reservas = await API.get(`/reservas/buscar?fecha=${fecha}`);
        renderTabla();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        mostrarLoading(false);
    }
}

function aplicarFiltros() {
    const fecha = document.getElementById("filter-fecha").value;
    const estado = document.getElementById("filter-estado").value;
    mostrarLoading(true);
    const promesa = fecha ? API.get(`/reservas/buscar?fecha=${fecha}`) : API.get("/reservas/");
    promesa
        .then(data => {
            reservas = data;
            if (estado) {
                reservas = reservas.filter(r => r.estado === estado);
            }
            renderTabla();
        })
        .catch(e => mostrarToast(e.message, "error"))
        .finally(() => mostrarLoading(false));
}

// ===== RENDER =====

function renderTabla() {
    const tbody = document.getElementById("tabla-body");
    if (!reservas || reservas.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="6">
                    <div class="empty-state">
                        <div class="empty-icon">📭</div>
                        <h3>No hay reservas registradas</h3>
                        <p>Crea una nueva reserva usando el botón "Nueva Reserva".</p>
                    </div>
                </td>
            </tr>`;
        return;
    }
    tbody.innerHTML = reservas.map(r => {
        const id = obtenerId(r);
        return `
            <tr>
                <td><strong>${obtenerNombreUsuario(r.usuario_id)}</strong></td>
                <td>${obtenerNombreEspacio(r.espacio_id)}</td>
                <td>${formatearFecha(r.fecha)}</td>
                <td>${formatearHora(r.hora_inicio)} - ${formatearHora(r.hora_fin)}</td>
                <td><span class="badge ${r.estado}">${r.estado}</span></td>
                <td>
                    <button class="btn btn-outline btn-sm" onclick="abrirModal('${id}')">Editar</button>
                    <button class="btn btn-danger btn-sm" onclick="preguntarEliminar('${id}')">Eliminar</button>
                </td>
            </tr>`;
    }).join("");
}

function mostrarLoading(active) {
    const tbody = document.getElementById("tabla-body");
    if (active) {
        tbody.innerHTML = `
            <tr>
                <td colspan="6">
                    <div class="loading">
                        <div class="loading-spinner"></div>
                        <span>Cargando reservas...</span>
                    </div>
                </td>
            </tr>`;
    }
}

// ===== MODAL =====

function abrirModal(id) {
    editandoId = id || null;
    document.getElementById("modal-titulo").textContent = id ? "Editar Reserva" : "Nueva Reserva";

    if (id) {
        const r = reservas.find(r => obtenerId(r) === id);
        if (r) {
            document.getElementById("form-usuario").value = r.usuario_id || "";
            document.getElementById("form-espacio").value = r.espacio_id || "";
            document.getElementById("form-fecha").value = formatearFecha(r.fecha);
            document.getElementById("form-hora-inicio").value = formatearHora(r.hora_inicio);
            document.getElementById("form-hora-fin").value = formatearHora(r.hora_fin);
            document.getElementById("form-estado").value = r.estado || "activa";
        }
    } else {
        // Set sensible defaults for new reservation
        const hoy = new Date().toISOString().split('T')[0]; // YYYY-MM-DD
        const ahora = new Date();
        // Round to nearest 30 minutes for start time
        const minutos = Math.ceil(ahora.getMinutes() / 30) * 30;
        const horaInicio = new Date(ahora.getFullYear(), ahora.getMonth(), ahora.getDate(), ahora.getHours(), minutos);
        const horaFin = new Date(horaInicio.getTime() + 60 * 60 * 1000); // 1 hour later
        
        const formatearHoraInput = (date) => {
            const hh = String(date.getHours()).padStart(2, '0');
            const mm = String(date.getMinutes()).padStart(2, '0');
            return `${hh}:${mm}`;
        };
        
        document.getElementById("form-usuario").value = "";
        document.getElementById("form-espacio").value = "";
        document.getElementById("form-fecha").value = hoy;
        document.getElementById("form-hora-inicio").value = formatearHoraInput(horaInicio);
        document.getElementById("form-hora-fin").value = formatearHoraInput(horaFin);
        document.getElementById("form-estado").value = "activa";
    }

    document.getElementById("modal-reserva").classList.add("active");
}

function cerrarModal() {
    document.getElementById("modal-reserva").classList.remove("active");
    editandoId = null;
}

async function guardarReserva() {
    const usuario = document.getElementById("form-usuario").value;
    const espacio = document.getElementById("form-espacio").value;
    const fecha = document.getElementById("form-fecha").value;
    const horaInicio = document.getElementById("form-hora-inicio").value;
    const horaFin = document.getElementById("form-hora-fin").value;
    const estado = document.getElementById("form-estado").value;

    if (!usuario || !espacio || !fecha || !horaInicio || !horaFin) {
        mostrarToast("Por favor completa todos los campos obligatorios", "error");
        return;
    }

    if (horaInicio >= horaFin) {
        mostrarToast("La hora de finalización debe ser posterior a la hora de inicio", "error");
        return;
    }

    // Validar que la fecha no sea en el pasado (opcional, pero buena UX)
    const hoy = new Date().toISOString().split('T')[0];
    if (fecha < hoy) {
        mostrarToast("La fecha no puede ser en el pasado", "error");
        return;
    }

    const body = {
        usuario_id: usuario,
        espacio_id: espacio,
        fecha: fecha,
        hora_inicio: horaInicio + ":00",
        hora_fin: horaFin + ":00",
        estado: estado,
    };

    const btnGuardar = document.getElementById("btn-guardar");
    btnGuardar.disabled = true;
    btnGuardar.textContent = "Guardando...";

    try {
        if (editandoId) {
            await API.put(`/reservas/${editandoId}`, body);
            mostrarToast("Reserva actualizada correctamente", "success");
        } else {
            await API.post("/reservas/", body);
            mostrarToast("Reserva creada correctamente", "success");
        }
        cerrarModal();
        await cargarReservas();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        btnGuardar.disabled = false;
        btnGuardar.textContent = "Guardar";
    }
}

// ===== ELIMINAR =====

function preguntarEliminar(id) {
    eliminarId = id;
    document.getElementById("confirm-mensaje").textContent =
        "¿Estás seguro de eliminar esta reserva? Esta acción no se puede deshacer.";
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
        await API.delete(`/reservas/${eliminarId}`);
        mostrarToast("Reserva eliminada correctamente", "success");
        cerrarConfirm();
        await cargarReservas();
    } catch (e) {
        mostrarToast(e.message, "error");
    } finally {
        document.getElementById("btn-confirm-eliminar").disabled = false;
        eliminarId = null;
    }
}


