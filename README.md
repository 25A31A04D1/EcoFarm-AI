🌱 EcoFarm AI – Sustainable Agriculture Assistant

📌 About the Project

EcoFarm AI is an AI-powered sustainable agriculture assistant designed to help farmers access farming-related information through a simple and user-friendly platform.

It uses a locally running AI model and an agriculture knowledge base to provide guidance in English and Telugu.

✨ Features

- AI-powered farming question answering
- English and Telugu language support
- Crop selection and pest management guidance
- Soil health information
- Water management assistance
- Farmer Learning Centre
- Agriculture knowledge base with source tracking
- Mobile-responsive user interface
- Local AI processing using Ollama

🛠️ Technologies Used

- Frontend: HTML, CSS, JavaScript
- Backend: Python, FastAPI
- AI Model: Qwen 2.5 (1.5B)
- AI Runtime: Ollama
- Data Storage: JSON Knowledge Base

📂 Project Structure

EcoFarm-AI/
├── backend/
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── knowledge_base/
│   └── agriculture_knowledge.json
├── requirements.txt
└── .gitignore

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd EcoFarm-AI

2. Create a virtual environment

python -m venv venv

3. Activate the environment (Windows)

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Install and run Ollama

Install Ollama and download the model:

ollama pull qwen2.5:1.5b

6. Start the backend

python -m uvicorn backend.main:app --reload

7. Start the frontend

Open "frontend/index.html" using VS Code Live Server.

🌍 Languages Supported

- English
- Telugu

🔮 Future Enhancements

- Weather-based farming recommendations
- Expanded agricultural knowledge base
- More regional language support
- Improved crop disease information
- Farmer feedback system

⚠️ Disclaimer

EcoFarm AI is a student project prototype. AI-generated agricultural suggestions are not independently verified and should not replace professional agricultural advice.

👩‍💻 Developed By

Bandaru Kalyani

B.Tech – Electronics and Communication Engineering

Pragati Engineering College

---

Making sustainable farming information more accessible through AI. 🌱