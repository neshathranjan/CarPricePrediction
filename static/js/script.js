document.addEventListener('DOMContentLoaded', () => {
    const companySelect = document.getElementById('company');
    const nameSelect = document.getElementById('name');
    const form = document.getElementById('prediction-form');
    const resultContainer = document.getElementById('result-container');
    const predictionText = document.getElementById('prediction-text');
    const predictBtn = document.getElementById('predict-btn');
    const loader = document.getElementById('loader');
    const btnContent = predictBtn.querySelector('.btn-content');

    // Load car names from the script tag
    const allCarNames = JSON.parse(document.getElementById('car-data').textContent);

    // Dynamic filtering of models based on company
    companySelect.addEventListener('change', () => {
        const selectedCompany = companySelect.value;
        nameSelect.innerHTML = '<option value="" disabled selected>Select Model</option>';
        
        const filteredNames = allCarNames.filter(name => name.startsWith(selectedCompany));
        
        filteredNames.forEach(name => {
            const option = document.createElement('option');
            option.value = name;
            option.textContent = name;
            nameSelect.appendChild(option);
        });

        nameSelect.disabled = false;
        nameSelect.classList.add('pulse');
        setTimeout(() => nameSelect.classList.remove('pulse'), 500);
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Show loading state
        btnContent.style.opacity = '0';
        loader.style.display = 'block';
        predictBtn.disabled = true;
        resultContainer.style.display = 'none';

        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (response.ok) {
                // Smooth reveal
                predictionText.textContent = result.prediction;
                resultContainer.style.display = 'block';
                resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            } else {
                alert(result.error || 'Something went wrong');
            }
        } catch (error) {
            console.error('Fetch error:', error);
            alert('Could not connect to the CarInsight AI server.');
        } finally {
            // Restore button state
            btnContent.style.opacity = '1';
            loader.style.display = 'none';
            predictBtn.disabled = false;
        }
    });
});
