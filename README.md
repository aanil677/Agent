# Intelligent Agent with Human Approval

This project implements a **stateful agent** that can classify user input into tasks, questions, notes, or unknown categories, and optionally execute actions with human approval. It is built using **LangChain**, **LangGraph**, and **OpenAI GPT models**.

---

## Features

- **Intent Classification**: Classifies input as `question`, `task`, `note`, or `unknown`.
- **Task Proposal**: Suggests actions like scheduling meetings or saving notes.
- **Human-in-the-loop Approval**: Requires approval before executing actions.
- **Persistent Storage**: Saves calendar events and notes to local files (`data/calendar.txt`, `data/notes.txt`).

---

## Usage
1. **Install dependencies**:
```bash
pip install -r requirements.txt

2. **Create .env file**:
OPENAI_API_KEY=your_api_key_here

3. **Run agent**
```bash
python3 main.py

4. **Interact with the agent:**
Type your messages.
For tasks or notes, approve actions when prompted.
Type exit or quit to stop the agent.