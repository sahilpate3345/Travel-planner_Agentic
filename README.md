# Travel-planner_Agentic 
# 🌍 Travel Planner using Agentic AI (CrewAI + Groq)


An **AI-powered Travel Planner** built with **CrewAI** and powered by **Groq LLMs** to automatically generate personalized travel itineraries, destination suggestions, budgets, and activity plans with ultra‑fast inference.

---

# 🚀 Features

* ⚡ **Groq ultra‑fast LLM inference**
* 🤖 **Agentic AI Architecture** using CrewAI
* 🧭 Destination research agent
* 💰 Budget planning agent
* 🗺️ Itinerary generation agent
* 🏨 Hotel & transport recommendation agent
* 📄 Final structured travel report
* 🌐 Easy API integrations (Maps, Weather, Booking, etc.)

---

# 🧠 Agents Overview

| Agent               | Role                                              |
| ------------------- | ------------------------------------------------- |
| **Research Agent**  | Finds best destinations based on user preferences |
| **Budget Agent**    | Estimates and optimizes total trip cost           |
| **Itinerary Agent** | Generates day‑wise travel schedule                |
| **Logistics Agent** | Suggests hotels, transport, and activities        |
| **Manager Agent**   | Coordinates workflow and compiles final plan      |

---

# 🏗️ Project Structure

```
.├── app.py
├── .env
├── requirements.txt
├── city_report.md
├── guide_report.md
├── travel_plan.md
│
├── travel_agents/
│ ├── agents.py
│ ├── __init__.py
│
├── travel_tasks/
│ ├── __init__.py
│ └── tasks.py
│
├── travel_tools/
│ └── search.py
│
├── streamlit_trip_advisor_app/
└── venv/



# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/travel-planner-agentic-ai.git
cd travel-planner
````

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\\Scripts\\activate   # Windows
source venv/bin/activate   # Mac/Linux
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here

```

---

# ▶️ Run the Project

```bash
app.py
```


### Example Output

* Day‑wise itinerary
* Estimated total budget
* Hotel recommendations
* Activities & places to visit
* Smart travel tips

---

# 🧩 Core Code Example (Groq + CrewAI)


---

# 📦 requirements.txt

```
crewai
langchain
langchain-groq
python-dotenv
```

---


---

# 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss improvements.

---

# 📜 License

Licensed under the **MIT License**.


---

⭐ If you like this project, consider giving it a star on GitHub!
