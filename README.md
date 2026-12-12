# Real-Time Log Monitoring System

A Python-based real-time log monitoring system that collects, processes, and displays application logs through a web dashboard.

## Overview

The Real-Time Log Monitoring System helps developers monitor application activities and identify errors through a centralized dashboard. It processes log events and displays them in real time using WebSockets.

## Features

- Real-time log monitoring.
- Automatic log file monitoring.
- Log classification by severity.
- Live dashboard updates.
- Log statistics and visualization.
- WebSocket-based communication.
- SQLite database integration.

## Technologies Used

**Backend:**
- Python
- FastAPI
- WebSockets
- Watchdog
- SQLite

**Frontend:**
- HTML
- CSS
- JavaScript
- Chart.js

## Project Structure

```text
Real-Time-Log-Monitoring/
│
├── backend/
│   ├── monitor.py
│   ├── processor.py
│   └── websocket_manager.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── logs/
├── generate_logs.py
├── test_websocket.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/vasudev2004/Real-Time-Log-Monitoring-System.git
```

2. Navigate to the project directory:

```bash
cd Real-Time-Log-Monitoring-System
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Start the backend server:

```bash
uvicorn backend.main:app --reload
```

Start the frontend in another terminal:

```bash
python -m http.server 5500 --directory frontend
```

Open the dashboard:

```text
http://localhost:5500
```

## Future Improvements

- Advanced log filtering and searching.
- Email notifications for critical errors.
- Log analytics and reporting.
- User authentication.
- Cloud deployment.

## Author

**Vasudev Jhawar**

- GitHub: https://github.com/vasudev2004

---

If you find this project useful, feel free to explore the repository.