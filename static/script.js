
document.addEventListener('DOMContentLoaded', function() {
    const promptInput = document.getElementById('promptInput');
    const generateButton = document.getElementById('generateButton');
    const outputArea = document.getElementById('outputArea');

    generateButton.addEventListener('click', async function() {
        const prompt = promptInput.value;
        if (!prompt) {
            outputArea.textContent = 'Please enter a prompt.';
            return;
        }

        outputArea.textContent = 'Generating text...';

        try {
            const response = await fetch('/generate_text', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ prompt: prompt })
            });

            const data = await response.json();

            if (data.generated_text) {
                outputArea.textContent = data.generated_text;
            } else if (data.error) {
                outputArea.textContent = `Error: ${data.error}`;
            } else {
                outputArea.textContent = 'Unknown error occurred.';
            }
        } catch (error) {
            outputArea.textContent = `Failed to connect to the server: ${error}`;
            console.error('Fetch error:', error);
        }
    });
});
