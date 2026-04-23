const dropzone = document.getElementById('dropzone');
const fileInput = document.getElementById('fileInput');
const uploadContent = document.getElementById('upload-content');
const spinner = document.getElementById('spinner');
const results = document.getElementById('results');
const errorBody = document.getElementById('error-body');
const resultSummary = document.getElementById('result-summary');
const downloadBtn = document.getElementById('download-btn');
const resetBtn = document.getElementById('reset-btn');

const API_URL = 'http://localhost:8001';

dropzone.addEventListener('click', () => fileInput.click());

dropzone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropzone.style.borderColor = '#6366f1';
    dropzone.style.background = 'rgba(99, 102, 241, 0.05)';
});

dropzone.addEventListener('dragleave', () => {
    dropzone.style.borderColor = 'rgba(255, 255, 255, 0.1)';
    dropzone.style.background = 'rgba(255, 255, 255, 0.05)';
});

dropzone.addEventListener('drop', (e) => {
    e.preventDefault();
    const files = e.dataTransfer.files;
    if (files.length) handleUpload(files[0]);
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length) handleUpload(e.target.files[0]);
});

resetBtn.addEventListener('click', () => {
    results.classList.add('hidden');
    dropzone.classList.remove('hidden');
    fileInput.value = '';
});

async function handleUpload(file) {
    uploadContent.classList.add('hidden');
    spinner.classList.remove('hidden');

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch(`${API_URL}/upload`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errData = await response.json().catch(() => null);
            const detail = errData?.detail || `Error en el servidor (${response.status})`;
            throw new Error(detail);
        }

        const data = await response.json();
        if (data.error) throw new Error(data.error);
        showResults(data);
    } catch (err) {
        alert('Hubo un error al procesar el archivo: ' + err.message);
        uploadContent.classList.remove('hidden');
        spinner.classList.add('hidden');
    }
}

function showResults(data) {
    errorBody.innerHTML = '';

    resultSummary.textContent = `Se detectaron ${data.error_count} errores/inconsistencias.`;

    if (data.error_count === 0) {
        document.getElementById('result-status').textContent = '¡Datos perfectos!';
        resultSummary.textContent = 'No se encontraron errores en el archivo.';
    } else {
        document.getElementById('result-status').textContent = 'Validación Completada';
    }

    (data.errors || []).forEach(err => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${err.Fila || '-'}</td>
            <td>${err.Columna || '-'}</td>
            <td>${err["Tipo de Error"] || '-'}</td>
            <td><code style="color: #c084fc">${err["Descripción"] || '-'}</code></td>
        `;
        errorBody.appendChild(row);
    });

    downloadBtn.href = `${API_URL}${data.report_url}`;

    dropzone.classList.add('hidden');
    spinner.classList.add('hidden');
    uploadContent.classList.remove('hidden');
    results.classList.remove('hidden');
}
