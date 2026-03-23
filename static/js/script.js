// Example JavaScript to enhance user experience
document.addEventListener("DOMContentLoaded", function() {
    console.log("App loaded successfully.");

    // Form submission feedback
    const form = document.querySelector('form[action="/predict"]');
    if (form) {
        form.addEventListener('submit', function() {
            const btn = form.querySelector('button');
            if (btn) {
                btn.textContent = 'Getting Songs...';
                btn.disabled = true;
            }
        });
    }
});
