// Configuración de la API
const API_BASE_URL = 'http://localhost:8000';

// Elementos del DOM
const customerInput = document.getElementById('customer');
const personInput = document.getElementById('person');
const inquiryInput = document.getElementById('inquiry');
const submitBtn = document.getElementById('submitBtn');
const clearBtn = document.getElementById('clearBtn');
const responseSection = document.getElementById('responseSection');
const responseContent = document.getElementById('responseContent');
const loadingIndicator = document.getElementById('loadingIndicator');
const statusDot = document.getElementById('statusDot');
const statusText = document.getElementById('statusText');

// Estado de la aplicación
let isProcessing = false;

// Inicialización
document.addEventListener('DOMContentLoaded', () => {
    console.log('✨ CrewAI Support App initialized');
    checkAPIHealth();
    setupEventListeners();
    loadFromLocalStorage();
});

// Configurar event listeners
function setupEventListeners() {
    submitBtn.addEventListener('click', handleSubmit);
    clearBtn.addEventListener('click', handleClear);

    // Guardar en localStorage mientras el usuario escribe
    [customerInput, personInput, inquiryInput].forEach(input => {
        input.addEventListener('input', saveToLocalStorage);
    });

    // Permitir enviar con Ctrl/Cmd + Enter
    inquiryInput.addEventListener('keydown', (e) => {
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            handleSubmit();
        }
    });
}

// Verificar salud de la API
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/health`);
        const data = await response.json();

        if (data.status === 'ok') {
            updateStatus('online', 'Conectado');
            console.log('✅ API conectada:', data.message);
        } else {
            updateStatus('warning', 'Advertencia');
        }
    } catch (error) {
        updateStatus('offline', 'Desconectado');
        console.error('❌ Error conectando con la API:', error);
    }
}

// Actualizar indicador de estado
function updateStatus(status, text) {
    statusDot.className = 'status-dot';
    statusText.textContent = text;

    const colors = {
        online: '#4facfe',
        offline: '#f5576c',
        warning: '#ffa726',
        processing: '#667eea'
    };

    statusDot.style.background = colors[status] || colors.online;
}

// Manejar envío del formulario
async function handleSubmit() {
    // Validaciones
    if (isProcessing) return;

    const customer = customerInput.value.trim();
    const person = personInput.value.trim();
    const inquiry = inquiryInput.value.trim();

    if (!customer || !person || !inquiry) {
        showError('Por favor, completa todos los campos');
        return;
    }

    // Preparar datos
    const requestData = {
        customer,
        person,
        inquiry
    };

    try {
        isProcessing = true;
        updateStatus('processing', 'Procesando...');
        showLoading();
        disableForm();

        console.log('📤 Enviando solicitud:', requestData);

        // Enviar solicitud a la API
        const response = await fetch(`${API_BASE_URL}/api/support`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(requestData)
        });

        if (!response.ok) {
            throw new Error(`Error HTTP: ${response.status}`);
        }

        const data = await response.json();
        console.log('📥 Respuesta recibida:', data);

        if (data.status === 'success') {
            displayResponse(data.response);
            updateStatus('online', 'Completado');
        } else {
            throw new Error(data.error || 'Error desconocido');
        }

    } catch (error) {
        console.error('❌ Error:', error);
        showError(`Error al procesar la solicitud: ${error.message}`);
        updateStatus('offline', 'Error');
    } finally {
        isProcessing = false;
        hideLoading();
        enableForm();

        // Restaurar estado después de unos segundos
        setTimeout(() => {
            if (!isProcessing) {
                updateStatus('online', 'Listo');
            }
        }, 3000);
    }
}

// Mostrar indicador de carga
function showLoading() {
    loadingIndicator.style.display = 'flex';
    responseSection.style.display = 'none';
}

// Ocultar indicador de carga
function hideLoading() {
    loadingIndicator.style.display = 'none';
}

// Deshabilitar formulario
function disableForm() {
    submitBtn.disabled = true;
    customerInput.disabled = true;
    personInput.disabled = true;
    inquiryInput.disabled = true;
    submitBtn.style.opacity = '0.6';
    submitBtn.querySelector('.btn-text').textContent = 'Procesando...';
}

// Habilitar formulario
function enableForm() {
    submitBtn.disabled = false;
    customerInput.disabled = false;
    personInput.disabled = false;
    inquiryInput.disabled = false;
    submitBtn.style.opacity = '1';
    submitBtn.querySelector('.btn-text').textContent = 'Obtener Soporte';
}

// Mostrar respuesta
function displayResponse(responseText) {
    // Convertir markdown a HTML
    const htmlContent = marked.parse(responseText);
    responseContent.innerHTML = htmlContent;

    // Mostrar sección de respuesta con animación
    responseSection.style.display = 'block';

    // Scroll suave hacia la respuesta
    setTimeout(() => {
        responseSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);

    // Animación de escritura (opcional)
    animateResponse();
}

// Animación de respuesta
function animateResponse() {
    const elements = responseContent.querySelectorAll('p, h1, h2, h3, ul, ol, pre');
    elements.forEach((el, index) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        setTimeout(() => {
            el.style.transition = 'all 0.5s ease';
            el.style.opacity = '1';
            el.style.transform = 'translateY(0)';
        }, index * 100);
    });
}

// Limpiar respuesta
function handleClear() {
    responseSection.style.display = 'none';
    responseContent.innerHTML = '';

    // Opcional: limpiar también los campos
    // customerInput.value = '';
    // personInput.value = '';
    // inquiryInput.value = '';
    // clearLocalStorage();
}

// Mostrar error
function showError(message) {
    responseContent.innerHTML = `
        <div style="padding: 1.5rem; background: rgba(245, 87, 108, 0.1); border: 1px solid rgba(245, 87, 108, 0.3); border-radius: 12px;">
            <h3 style="color: #f5576c; margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.5rem;">
                <span>⚠️</span> Error
            </h3>
            <p style="color: #f5576c; margin: 0;">${message}</p>
        </div>
    `;
    responseSection.style.display = 'block';
}

// Guardar en localStorage
function saveToLocalStorage() {
    const data = {
        customer: customerInput.value,
        person: personInput.value,
        inquiry: inquiryInput.value
    };
    localStorage.setItem('crewai_support_data', JSON.stringify(data));
}

// Cargar desde localStorage
function loadFromLocalStorage() {
    const saved = localStorage.getItem('crewai_support_data');
    if (saved) {
        try {
            const data = JSON.parse(saved);
            customerInput.value = data.customer || '';
            personInput.value = data.person || '';
            inquiryInput.value = data.inquiry || '';
        } catch (error) {
            console.error('Error al cargar datos guardados:', error);
        }
    }
}

// Limpiar localStorage
function clearLocalStorage() {
    localStorage.removeItem('crewai_support_data');
}

// Utilidad: Formatear fecha
function formatDate(date = new Date()) {
    return new Intl.DateTimeFormat('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    }).format(date);
}

// Log de bienvenida
console.log(`
╔══════════════════════════════════════════╗
║     CrewAI Support - Flow IA 2026       ║
║     Asistente Inteligente de Soporte    ║
╚══════════════════════════════════════════╝

Estado: Inicializado ✅
API: ${API_BASE_URL}
Hora: ${formatDate()}
`);

