function switchTab(tab) {
    // Update tab buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(`${tab}-tab`).classList.add('active');
}

// File info display
document.getElementById('pdf-file')?.addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        const size = (file.size / 1024).toFixed(2);
        document.getElementById('pdf-info').textContent = `${file.name} (${size} KB)`;
    }
});

document.getElementById('cover-image')?.addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        const size = (file.size / 1024).toFixed(2);
        document.getElementById('image-info').textContent = `${file.name} (${size} KB)`;
    }
});

document.getElementById('encoded-image')?.addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        const size = (file.size / 1024).toFixed(2);
        document.getElementById('encoded-info').textContent = `${file.name} (${size} KB)`;
    }
});

// Encode form submission
document.getElementById('encode-form')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const pdfFile = document.getElementById('pdf-file').files[0];
    const imageFile = document.getElementById('cover-image').files[0];
    const resultDiv = document.getElementById('encode-result');
    const btnText = document.getElementById('encode-btn-text');
    const spinner = document.getElementById('encode-spinner');
    const submitBtn = e.target.querySelector('button[type="submit"]');
    
    if (!pdfFile || !imageFile) {
        showResult(resultDiv, 'error', 'Please select both PDF and image files');
        return;
    }
    
    // Show loading state
    btnText.style.display = 'none';
    spinner.style.display = 'block';
    submitBtn.disabled = true;
    
    const formData = new FormData();
    formData.append('pdf', pdfFile);
    formData.append('image', imageFile);
    
    try {
        const response = await fetch('/encode', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showResult(resultDiv, 'success', 
                `<h3>✓ Success!</h3>
                <p>${data.message}</p>
                <p>PDF Size: ${(data.pdf_size / 1024).toFixed(2)} KB</p>
                <a href="/download/${data.filename}" class="download-btn">Download Encoded Image</a>`
            );
        } else {
            showResult(resultDiv, 'error', `<h3>✗ Error</h3><p>${data.error}</p>`);
        }
    } catch (error) {
        showResult(resultDiv, 'error', `<h3>✗ Error</h3><p>Network error: ${error.message}</p>`);
    } finally {
        btnText.style.display = 'inline';
        spinner.style.display = 'none';
        submitBtn.disabled = false;
    }
});

// Decode form submission
document.getElementById('decode-form')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const imageFile = document.getElementById('encoded-image').files[0];
    const resultDiv = document.getElementById('decode-result');
    const btnText = document.getElementById('decode-btn-text');
    const spinner = document.getElementById('decode-spinner');
    const submitBtn = e.target.querySelector('button[type="submit"]');
    
    if (!imageFile) {
        showResult(resultDiv, 'error', 'Please select an encoded image');
        return;
    }
    
    // Show loading state
    btnText.style.display = 'none';
    spinner.style.display = 'block';
    submitBtn.disabled = true;
    
    const formData = new FormData();
    formData.append('image', imageFile);
    
    try {
        const response = await fetch('/decode', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showResult(resultDiv, 'success', 
                `<h3>✓ Success!</h3>
                <p>${data.message}</p>
                <p>PDF Size: ${(data.pdf_size / 1024).toFixed(2)} KB</p>
                <a href="/download/${data.filename}" class="download-btn">Download Decoded PDF</a>`
            );
        } else {
            showResult(resultDiv, 'error', `<h3>✗ Error</h3><p>${data.error}</p>`);
        }
    } catch (error) {
        showResult(resultDiv, 'error', `<h3>✗ Error</h3><p>Network error: ${error.message}</p>`);
    } finally {
        btnText.style.display = 'inline';
        spinner.style.display = 'none';
        submitBtn.disabled = false;
    }
});

function showResult(element, type, message) {
    element.className = `result ${type}`;
    element.innerHTML = message;
    element.style.display = 'block';
}
