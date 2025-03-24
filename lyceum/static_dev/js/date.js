document.addEventListener('DOMContentLoaded', function() {
    const serverYear = parseInt("{% now 'Y' %}");
    const serverTime = new Date("{% now 'c' %}").getTime();
    
    const clientDate = new Date();
    const clientYear = clientDate.getFullYear();
    const clientTime = clientDate.getTime();
    
    const timeDifference = Math.abs(clientTime - serverTime);
    
    if (timeDifference < 86400000 && clientYear !== serverYear) {
        document.getElementById('year').textContent = clientYear;
    }
});