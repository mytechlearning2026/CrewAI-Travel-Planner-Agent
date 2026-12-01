# ✈️ CrewAI Travel Planner Agent

A beginner-friendly AI Travel Planner built using **CrewAI** and **OpenAI**. This project uses an AI agent to recommend three must-visit tourist attractions based on the city entered by the user.

## 🎯 Project Objective

The objective of this project is to build an AI agent using CrewAI that accepts a city name from the user and generates personalized tourist attraction recommendations.

## 🛠️ Technologies Used

- Python 3.11
- CrewAI
- OpenAI GPT-4o-mini
- Python-dotenv

## 🤖 How It Works

1. The user enters a city name.
2. The Travel Planner Agent receives the city.
3. The agent processes the assigned task.
4. The AI recommends exactly three tourist attractions.
5. The program displays the results in the terminal.

## 🧠 Agent Details

**Agent Role:** Travel Planner

**Goal:** Find the best tourist attractions in the selected city.

**Backstory:** An experienced travel planner who helps people discover amazing places to visit.

## 📋 Features

- Interactive city input
- AI-powered travel recommendations
- CrewAI Agent and Task implementation
- Simple terminal-based execution
- Recommendations with descriptions and reasons to visit

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/mytechlearning2026/CrewAI-Travel-Planner-Agent.git
```

### 2. Navigate to the project folder

```bash
cd CrewAI-Travel-Planner-Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install crewai python-dotenv
```

### 6. Configure your API key

Create a `.env` file in the project folder:

```env
OPENAI_API_KEY=your_api_key_here
MODEL=openai/gpt-4o-mini
```

**Important:** Never upload your API key or `.env` file to GitHub.

### 7. Run the project

```bash
python travel_planner.py
```

Enter your preferred city when prompted.

## 📸 Sample Output

The AI Travel Planner was tested successfully with:

- Chennai
- Mumbai
- Delhi

The agent generated three tourist attraction recommendations for each city.

## 📚 Learning Outcomes

Through this project, I learned:

- What AI Agents are
- How to create an Agent using CrewAI
- How to define an Agent's Role, Goal, and Backstory
- How to create Tasks
- How to define Expected Output
- How to create a Crew
- How to execute an AI agent using `kickoff()`
- How to use environment variables to protect API keys

## 👩‍💻 Author

**Rajkanna**

AI & Automation Learner

GitHub: [mytechlearning2026](https://github.com/mytechlearning2026)
