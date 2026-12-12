const API_URL = "http://127.0.0.1:8000";
const WS_URL = "ws://127.0.0.1:8000/ws/logs";

// Log statistics
let statistics = {
    INFO: 0,
    WARNING: 0,
    ERROR: 0,
    CRITICAL: 0
};

// Store all logs
let allLogs = [];


// Chart configuration
const ctx = document.getElementById("logChart");

const logChart = new Chart(ctx, {
    type: "doughnut",

    data: {
        labels: ["INFO", "WARNING", "ERROR", "CRITICAL"],

        datasets: [{
            data: [0, 0, 0, 0],
            backgroundColor: [
                "#16a34a",
                "#eab308",
                "#ea580c",
                "#dc2626"
            ]
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: true
    }
});


// Update statistics cards
function updateStatistics() {

    const total =
        statistics.INFO +
        statistics.WARNING +
        statistics.ERROR +
        statistics.CRITICAL;

    document.getElementById("total-count").textContent = total;
    document.getElementById("info-count").textContent = statistics.INFO;
    document.getElementById("warning-count").textContent = statistics.WARNING;
    document.getElementById("error-count").textContent = statistics.ERROR;
    document.getElementById("critical-count").textContent = statistics.CRITICAL;

    // Update chart
    logChart.data.datasets[0].data = [
        statistics.INFO,
        statistics.WARNING,
        statistics.ERROR,
        statistics.CRITICAL
    ];

    logChart.update();
}


// Display filtered logs
function renderLogs() {

    const table = document.getElementById("logs-table");

    const searchText = document
        .getElementById("search-input")
        .value.toLowerCase();

    const selectedLevel = document
        .getElementById("level-filter")
        .value;

    table.innerHTML = "";

    const filteredLogs = allLogs.filter(log => {

        const matchesLevel =
            selectedLevel === "ALL" ||
            log.level === selectedLevel;

        const matchesSearch =
            String(log.message).toLowerCase().includes(searchText);

        return matchesLevel && matchesSearch;
    });

    if (filteredLogs.length === 0) {

        table.innerHTML = `
            <tr>
                <td colspan="4">No logs found</td>
            </tr>
        `;

        return;
    }

    filteredLogs.forEach(log => {

        const row = document.createElement("tr");

        // Highlight ERROR and CRITICAL logs
        if (log.level === "CRITICAL") {
            row.classList.add("critical-row");
        }
        else if (log.level === "ERROR") {
            row.classList.add("error-row");
        }

        const values = [
            log.id || "-",
            log.timestamp,
            log.level,
            log.message
        ];

        values.forEach(value => {

            const cell = document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);
        });

        table.appendChild(row);
    });
}


// Add new log
function addLogToTable(log, id = "-") {

    allLogs.unshift({
        id: id,
        timestamp: log.timestamp,
        level: log.level,
        message: log.message
    });

    // Keep latest 100 logs
    allLogs = allLogs.slice(0, 100);

    renderLogs();
}


// Load existing statistics
async function loadStatistics() {

    try {

        const response = await fetch(`${API_URL}/stats`);

        if (!response.ok) {
            throw new Error("Unable to load statistics");
        }

        const data = await response.json();

        statistics.INFO = data.INFO || 0;
        statistics.WARNING = data.WARNING || 0;
        statistics.ERROR = data.ERROR || 0;
        statistics.CRITICAL = data.CRITICAL || 0;

        updateStatistics();

    } catch (error) {

        console.error("Statistics Error:", error);

    }
}


// Load existing logs
async function loadLogs() {

    try {

        const response = await fetch(`${API_URL}/logs?limit=100`);

        if (!response.ok) {
            throw new Error("Unable to load logs");
        }

        const logs = await response.json();

        allLogs = logs;

        renderLogs();

    } catch (error) {

        console.error("Logs Error:", error);

    }
}


// Critical error notification
function showCriticalAlert(log) {

    console.error("CRITICAL ALERT:", log.message);

    // Browser notification
    if ("Notification" in window) {

        if (Notification.permission === "granted") {

            new Notification("CRITICAL ALERT!", {
                body: log.message
            });

        }
        else if (Notification.permission === "default") {

            Notification.requestPermission();

        }
    }

    // Browser alert
    alert("CRITICAL ERROR: " + log.message);
}


// Connect WebSocket
function connectWebSocket() {

    const status = document.getElementById("connection-status");

    const socket = new WebSocket(WS_URL);

    socket.onopen = function () {

        status.textContent = "Connected";
        status.style.color = "green";

        console.log("WebSocket Connected!");

    };

    socket.onmessage = function (event) {

        const log = JSON.parse(event.data);

        console.log("New Log Received:", log);

        // Update statistics
        if (statistics[log.level] !== undefined) {

            statistics[log.level]++;

        }

        updateStatistics();

        // Display new log
        addLogToTable(log);

        // Show critical alert
        if (log.level === "CRITICAL") {

            showCriticalAlert(log);

        }

    };

    socket.onclose = function () {

        status.textContent = "Disconnected";
        status.style.color = "red";

        console.log("WebSocket Disconnected. Reconnecting...");

        setTimeout(connectWebSocket, 3000);

    };

    socket.onerror = function (error) {

        console.error("WebSocket Error:", error);

        socket.close();

    };
}


// Search functionality
document.getElementById("search-input")
    .addEventListener("input", renderLogs);


// Log-level filtering
document.getElementById("level-filter")
    .addEventListener("change", renderLogs);


// Export filtered logs to CSV
function exportCSV() {

    const searchText = document
        .getElementById("search-input")
        .value.toLowerCase();

    const selectedLevel = document
        .getElementById("level-filter")
        .value;

    const filteredLogs = allLogs.filter(log => {

        const matchesLevel =
            selectedLevel === "ALL" ||
            log.level === selectedLevel;

        const matchesSearch =
            String(log.message).toLowerCase().includes(searchText);

        return matchesLevel && matchesSearch;
    });

    if (filteredLogs.length === 0) {

        alert("No logs available to export!");

        return;
    }

    const headers = ["ID", "Timestamp", "Level", "Message"];

    const rows = filteredLogs.map(log => [
        log.id || "",
        log.timestamp,
        log.level,
        log.message
    ]);

    const csvContent = [headers, ...rows]
        .map(row =>
            row.map(value =>
                `"${String(value ?? "").replace(/"/g, '""')}"`
            ).join(",")
        )
        .join("\r\n");

    const blob = new Blob(
        ["\uFEFF" + csvContent],
        { type: "text/csv;charset=utf-8;" }
    );

    const link = document.createElement("a");

    const url = URL.createObjectURL(blob);

    link.href = url;
    link.download = "log_report.csv";

    link.click();

    URL.revokeObjectURL(url);
}


// Export button event
document.getElementById("export-btn")
    .addEventListener("click", exportCSV);


// Start dashboard
async function startDashboard() {

    await loadStatistics();

    await loadLogs();

    connectWebSocket();

}

startDashboard();