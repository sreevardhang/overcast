// AI assistance: structure and review; implementation by project author.
const chartData = JSON.parse(document.getElementById("chart-data").textContent);

function lineChart(canvasId, labels, datasets, unit) {
    new Chart(document.getElementById(canvasId), {
        type: "line",
        data: { labels, datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    title: {
                        display: true,
                        text: `Temperature (${unit})`,
                    },
                },
            },
        },
    });
}

lineChart(
    "hourly-chart",
    chartData.hourly.labels,
    [{
        label: "Temperature",
        data: chartData.hourly.temps,
        borderColor: "rgb(54, 162, 235)",
        tension: 0.25,
        pointRadius: 0,
    }],
    chartData.units.temperature_2m,
);

lineChart(
    "daily-chart",
    chartData.daily.labels,
    [
        {
            label: "High",
            data: chartData.daily.highs,
            borderColor: "rgb(255, 99, 132)",
            tension: 0.25,
        },
        {
            label: "Low",
            data: chartData.daily.lows,
            borderColor: "rgb(54, 162, 235)",
            tension: 0.25,
        },
    ],
    chartData.units.temperature_2m,
);
