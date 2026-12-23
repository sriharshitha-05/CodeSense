console.log("CodeSense JavaScript Loaded Successfully!");
const codeInput = document.getElementById("codeInput");
const analyzeBtn = document.getElementById("analyzeBtn");

let typingTimer;

async function analyzeCode() {
    const code = codeInput.value;

    if (!code.trim()) {
        document.getElementById("language").textContent = "Waiting...";
        document.getElementById("libraries").textContent = "None detected";
        document.getElementById("status").textContent = "Not Started";
        return;
    }

    document.getElementById("status").textContent = "Analyzing...";

    try {
        const response = await fetch("http://127.0.0.1:5000/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                code: code,
                filename: "sample." + document.getElementById("languageSelect").value
            })
        });

        const result = await response.json();

        document.getElementById("language").textContent = result.language;
        document.getElementById("libraries").textContent =
            result.libraries.length
                ? result.libraries.join(", ")
                : "None detected";

        document.getElementById("status").textContent = result.status;

    } catch (error) {
        document.getElementById("status").textContent = "Connection Error";
        console.error(error);
    }
}

codeInput.addEventListener("input", () => {
    clearTimeout(typingTimer);
    document.getElementById("status").textContent = "Waiting for input...";

    typingTimer = setTimeout(analyzeCode, 800);
});

analyzeBtn.addEventListener("click", analyzeCode);

async function loadActivity() {
    try {
        const response = await fetch("http://127.0.0.1:5000/activity");
        const data = await response.json();

        document.getElementById("totalTime").textContent =
            data.total_minutes.toFixed(2) + " min";

        document.getElementById("totalSessions").textContent =
            data.total_sessions;

        const languageTotals = {};

data.sessions.forEach(session => {
    const lang = session.language;
    languageTotals[lang] = (languageTotals[lang] || 0) +
        session.duration_minutes;
});

const chartCanvas = document.getElementById("languageChart");

if (chartCanvas) {
    const labels = Object.keys(languageTotals);
    const values = Object.values(languageTotals);

    if (window.languageChart instanceof Chart) {
        window.languageChart.destroy();
    }

    window.languageChart = new Chart(chartCanvas, {
        type: "doughnut",
        data: {
            labels: labels.length ? labels : ["No activity yet"],
            datasets: [{
                data: labels.length ? values : [1]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: "bottom"
                }
            }
        }
    });
}

        const history = document.getElementById("sessionHistory");

        if (data.sessions.length === 0) {
            history.innerHTML = `
                <tr>
                    <td colspan="3">No sessions yet</td>
                </tr>`;
            return;
        }

        history.innerHTML = data.sessions.map(session => `
            <tr>
                <td>${session.language}</td>
                <td>${session.start_time}</td>
                <td>${session.duration_minutes} min</td>
            </tr>
        `).join("");

    } catch (error) {
        console.error("Activity loading error:", error);
    }
}

loadActivity();
setInterval(loadActivity, 5000);

document.getElementById("startTracking").addEventListener("click", async () => {
    const language = document.getElementById("languageSelect").selectedOptions[0].text;

    try {
        const response = await fetch("http://127.0.0.1:5000/start-session", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ language: language })
        });

        const result = await response.json();

        document.getElementById("trackingStatus").textContent =
            result.message || result.error;

        loadActivity();

    } catch (error) {
        document.getElementById("trackingStatus").textContent =
            "Unable to start tracking";
    }
});

document.getElementById("stopTracking").addEventListener("click", async () => {
    try {
        const response = await fetch("http://127.0.0.1:5000/stop-session", {
            method: "POST"
        });

        const result = await response.json();

        document.getElementById("trackingStatus").textContent =
            result.error || "Coding session stopped successfully";

        loadActivity();

    } catch (error) {
        document.getElementById("trackingStatus").textContent =
            "Unable to stop tracking";
    }
});

document.getElementById("runBtn").addEventListener("click", async () => {
    const code = codeInput.value;
    const language = document.getElementById("languageSelect").selectedOptions[0].text;
    const output = document.getElementById("codeOutput");

    if (!code.trim()) {
        output.textContent = "Please enter some code.";
        return;
    }

    output.textContent = "Running your program...";

    try {
        const response = await fetch("http://127.0.0.1:5000/run", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                code: code,
                language: language
            })
        });

        const result = await response.json();

        output.textContent = result.error || result.output || result.status || "Program executed. No output produced.";

    } catch (error) {
        output.textContent = "Unable to connect to the execution server.";
        console.error(error);
    }
});