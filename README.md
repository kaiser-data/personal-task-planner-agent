# Personal Task Planner Agent

A conversational AI assistant for task management using multi-agent orchestration.

**Built for:** 5-Day AI Agents Intensive Course with Google - Capstone Project
**Track:** Concierge Agents
**Status:** ✅ Submitted to Kaggle

---

## Problem Statement

Managing daily tasks and staying productive is a universal challenge. People often forget important tasks, struggle to prioritize, and don't allocate time effectively.

## Solution

The Personal Task Planner Agent is a conversational AI system that allows users to manage their tasks through natural language. Instead of clicking through forms, users simply tell the agent what they need to do.

**Key capabilities:**
- Add, view, and complete tasks through conversation
- Automatic task categorization and prioritization
- Intelligent time-blocking suggestions based on priority
- Daily productivity summaries
- Stateful conversations that remember context

## Architecture

```
                +------------------------+
                |     Orchestrator       |
                |    (Root Agent)        |
                +-----------+------------+
                            |
           +----------------+----------------+
           |                                 |
+----------v----------+         +-----------v-----------+
|    Task Manager     |         |       Planner         |
|    (Sub-Agent)      |         |     (Sub-Agent)       |
+---------------------+         +-----------------------+
| - add_task          |         | - get_daily_summary   |
| - get_tasks         |         | - suggest_time_blocks |
| - complete_task     |         | - get_current_datetime|
+---------------------+         +-----------------------+
```

## Features Demonstrated

| # | Feature | Course Day | Implementation |
|---|---------|------------|----------------|
| 1 | **Multi-agent system** | Day 1 | Orchestrator delegates to Task Manager and Planner sub-agents |
| 2 | **Custom Tools** | Day 2 | 6 Python functions as agent tools |
| 3 | **Sessions & Memory** | Day 3 | InMemorySessionService for stateful conversations |
| 4 | **Observability** | Day 4 | Structured logging with tool call tracing |

## Quick Start

### Prerequisites
- Python 3.10+
- Google AI API key

### Installation

```bash
pip install google-adk google-genai
```

### Configuration

```bash
export GOOGLE_API_KEY="your-api-key"
```

### Run

```bash
cd task_planner_agent
python task_planner_agent.py
```

Or use the Jupyter notebook: `task_planner_notebook.ipynb`

## Example Conversation

```
User: Hi! What can you help me with?
Agent: Hello! I'm your Personal Task Planner. I can help you manage
       your tasks and plan your day productively.

User: Add a task: Finish capstone project, priority high, category work
Agent: Done! I've added "Finish capstone project" as a high priority work task.

User: Give me a daily summary
Agent: You have 1 pending task. 1 is high priority.

User: Suggest time blocks for my tasks
Agent: Here's your suggested schedule:
       - 09:00-10:00: Finish capstone project (high, 60 min)
```

## Technologies Used

- **Google ADK** - Agent Development Kit for multi-agent orchestration
- **Gemini 2.0 Flash** - LLM powering the agents
- **Python 3.10+** - Implementation language
- **InMemorySessionService** - Session state management

## Project Structure

```
├── README.md
├── task_planner_agent/
│   ├── task_planner_agent.py      # Main Python implementation
│   ├── task_planner_notebook.ipynb # Kaggle notebook version
│   ├── requirements.txt           # Dependencies
│   └── README.md                  # Detailed documentation
└── SUBMISSION_WRITEUP.md          # Kaggle submission text
```

## License

MIT

---

*Built for the 5-Day AI Agents Intensive Course with Google - Capstone Project*
