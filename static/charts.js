const chartData = JSON.parse(document.getElementById("chart-data").textContent);

new Chart(document.getElementById("hourly-chart"), {
    type: "line",
    data: {
        labels: chartData.hourly.labels,
        datasets: [{
            label: `Temperature (${chartData.units.temperature_2m})`,
            data: chartData.hourly.temps,
            borderColor: "rgb(54, 162, 235)",
            tension: 0.25,
        }],
    },
    options: {
        responsive: true,
        scales: {
            y: {
                title: {
                    display: true,
                    text: `Temperature (${chartData.units.temperature_2m})`,
                },
            },
        },
    },
});

new Chart(document.getElementById("daily-chart"), {
    type: "line",
    data: {
        labels: chartData.daily.labels,
        datasets: [
            {
                label: `High (${chartData.units.temperature_2m})`,
                data: chartData.daily.highs,
                borderColor: "rgb(255, 99, 132)",
                tension: 0.25,
            },
            {
                label: `Low (${chartData.units.temperature_2m})`,
                data: chartData.daily.lows,
                borderColor: "rgb(54, 162, 235)",
                tension: 0.25,
            },
        ],
    },
    options: {
        responsive: true,
        scales: {
            y: {
                title: {
                    display: true,
                    text: `Temperature (${chartData.units.temperature_2m})`,
                },
            },
        },
    },
});
