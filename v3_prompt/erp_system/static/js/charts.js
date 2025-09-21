document.addEventListener('DOMContentLoaded', function () {
    const charts = document.querySelectorAll('.chart');
    charts.forEach(chartElem => {
        const ctx = chartElem.getContext('2d');
        new Chart(ctx, {
            type: chartElem.dataset.type,
            data: JSON.parse(chartElem.dataset.chart),
            options: {
                responsive: true,
                maintainAspectRatio: false,
            }
        });
    });
});
