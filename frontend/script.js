const influenceChart = new Chart(document.getElementById('influenceChart'), {
    type: 'pie',
    data: {
        labels: ['Influenced', 'Not Influenced'],
        datasets: [{
            data: [0, 0]
        }]
    }
});

const platformChart = new Chart(document.getElementById('platformChart'), {
    type: 'bar',
    data: {
        labels: ['Facebook', 'YouTube', 'Instagram'],
        datasets: [{
            label: 'Usage',
            data: [0, 0, 0]
        }]
    }
});

const ageChart = new Chart(document.getElementById('ageChart'), {
    type: 'bar',
    data: {
        labels: ['18-25', '26-35', '36+'],
        datasets: [{
            label: 'Users',
            data: [0, 0, 0]
        }]
    }
});

fetch("http://127.0.0.1:5000/predict")
.then(res => res.json())
.then(data => {
    console.log("DATA FROM BACKEND:", data); // 👈 ADD THIS

    influenceChart.data.datasets[0].data = data.influence;
    influenceChart.update();

    platformChart.data.datasets[0].data = data.platform;
    platformChart.update();

    ageChart.data.datasets[0].data = data.age;
    ageChart.update();

    document.getElementById("insight").innerHTML = `
        Chi-Square Value: ${data.chi} <br>
        ${data.insight}
    `;
})
.catch(err => console.error("ERROR:", err));
