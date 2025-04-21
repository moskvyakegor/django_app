document.addEventListener('DOMContentLoaded', function() {
    const yearElement = document.getElementById('year');
    const serverYear = parseInt(yearElement.textContent);

    const clientDate = new Date();
    const clientYear = clientDate.getFullYear();

    const serverDate = new Date(serverYear, 0, 1);

    const timeDifference = Math.abs(clientDate - serverDate);
    const oneDayMs = 24 * 60 * 60 * 1000;

    if (clientYear !== serverYear && timeDifference < oneDayMs) {
        yearElement.textContent = clientYear;
    }
});