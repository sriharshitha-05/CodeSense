# CodeSense – Live Code Detection & Developer Activity Tracking System

CodeSense is a developer productivity application designed to detect programming languages and libraries from source code while tracking coding sessions and presenting activity analytics through an interactive dashboard.

## 🚀 Features

- **Live Code Detection:** Identify programming languages from source code.
- **Library Detection:** Detect commonly used libraries and frameworks.
- **Activity Tracking:** Track coding sessions and session duration.
- **Analytics Dashboard:** Visualize coding activity through charts.
- **Output Console:** Interface for displaying program execution results.
- **Multi-language Interface:** Language selection for different programming languages.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Code Detection | Pygments, Regular Expressions |
| Data Processing | Pandas, NumPy |
| Charts | Chart.js |
| Database | MySQL (planned) |
| Code Execution | Judge0 API integration (in progress) |

## 📁 Project Structure

```text
CodeSense/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── app.py
│   ├── detector.py
│   ├── activity_tracker.py
│   ├── analytics.py
│   └── execution_service.py
│
├── database/
│   └── schema.sql
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sriharshitha-05/CodeSense.git
```

### 2. Navigate to the project folder

```bash
cd CodeSense
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the backend server

```bash
python backend/app.py
```

### 7. Open the frontend

Open `frontend/index.html` in your web browser.

Backend API runs at:

`http://127.0.0.1:5000/`

## 🔮 Future Enhancements

- MySQL database integration for persistent activity records.
- Reliable free code execution API integration.
- Advanced developer productivity analytics.
- More programming language and framework detection.
- Improved coding activity monitoring.

## 👩‍💻 Developer

**Bugidi Sri Harshitha**

B.E. Information Technology  
Chaitanya Bharathi Institute of Technology (CBIT), Hyderabad

GitHub: [sriharshitha-05](https://github.com/sriharshitha-05)

---

⭐ If you find this project interesting, consider giving the repository a star!
