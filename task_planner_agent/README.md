# Personal Task Planner Agent

## 5-Day AI Agents Intensive Course - Capstone Project

**Track:** Concierge Agents

---

## Problem Statement

Managing daily tasks and staying productive is a universal challenge. People often:
- Forget important tasks throughout the day
- Struggle to prioritize what to work on next
- Don't allocate time effectively for different activities
- Lose context switching between task management apps and their work

## Solution

A conversational AI agent that acts as a personal task planner, allowing users to manage their tasks through natural language while receiving intelligent suggestions for organizing their day.

## Architecture

```
                    +------------------------+
                    |     Orchestrator       |
                    |   (Root Agent)         |
                    | - Routes requests      |
                    | - Manages context      |
                    +----------+-------------+
                               |
            +------------------+------------------+
            |                                     |
  +---------v-----------+           +-------------v-----------+
  |   Task Manager      |           |       Planner           |
  |   (Sub-Agent)       |           |     (Sub-Agent)         |
  +---------------------+           +-------------------------+
  | Tools:              |           | Tools:                  |
  | - add_task          |           | - get_daily_summary     |
  | - get_tasks         |           | - suggest_time_blocks   |
  | - complete_task     |           | - get_current_datetime  |
  +---------------------+           +-------------------------+
```

## Features Demonstrated

| # | Feature | Course Day | Implementation |
|---|---------|------------|----------------|
| 1 | **Multi-agent system** | Day 1 | Orchestrator + Task Manager + Planner agents |
| 2 | **Custom Tools** | Day 2 | 6 Python functions as agent tools |
| 3 | **Sessions & Memory** | Day 3 | InMemorySessionService for stateful conversations |
| 4 | **Observability** | Day 4 | Logging with timestamps and trace info |

### Feature Details

#### 1. Multi-Agent System (Day 1)
- **Root Orchestrator**: Routes user requests to appropriate specialist
- **Task Manager Agent**: Handles CRUD operations on tasks
- **Planner Agent**: Provides summaries and scheduling suggestions

#### 2. Custom Tools (Day 2)
Six custom Python functions:
- `get_current_datetime()` - Returns current date/time for scheduling context
- `add_task()` - Creates a new task with priority and category
- `get_tasks()` - Retrieves tasks with optional filtering
- `complete_task()` - Marks a task as completed
- `get_daily_summary()` - Generates productivity summary
- `suggest_time_blocks()` - Creates priority-based schedule suggestions

#### 3. Sessions & Memory (Day 3)
- Uses `InMemorySessionService` for conversation state
- Maintains task context across multiple turns
- Supports multiple users with separate sessions

#### 4. Observability (Day 4)
- Python logging with structured format
- Tool call tracing with `[TOOL]` markers
- Chat interaction logging with `[CHAT]` markers

## Setup

### Prerequisites
- Python 3.10+
- Google AI API key

### Installation

```bash
pip install google-adk google-genai
```

### Configuration

Set your Google AI API key:
```bash
export GOOGLE_API_KEY="your-api-key"
```

Or in Python:
```python
import os
os.environ["GOOGLE_API_KEY"] = "your-api-key"
```

### Running

```bash
python task_planner_agent.py
```

Or use the Jupyter notebook for interactive exploration.

## Usage Examples

```
You: Hi! What can you help me with?
Agent: Hello! I'm your Personal Task Planner. I can help you manage tasks
       and plan your day. Would you like to add a task or see your schedule?

You: Add a task: Finish capstone project, priority high, category work
Agent: I've added "Finish capstone project" as a high priority work task.

You: Give me a daily summary
Agent: You have 1 pending task. 1 is high priority. Would you like me to
       suggest time blocks for completing your tasks?

You: Yes, suggest time blocks
Agent: Based on priority, here's your suggested schedule:
       - 09:00-10:00: Finish capstone project (high priority, 60 min)
```

## File Structure

```
task_planner_agent/
├── README.md                    # This file
├── requirements.txt             # Dependencies
├── task_planner_agent.py        # Main Python implementation
└── task_planner_notebook.ipynb  # Kaggle notebook version
```

## Value Proposition

This agent helps individuals:
- **Save time** by quickly capturing tasks through natural conversation
- **Stay organized** with automatic categorization and prioritization
- **Be more productive** with intelligent time-blocking suggestions
- **Track progress** through daily summaries and completion status

## Future Enhancements

- Calendar API integration (Google Calendar)
- Persistent database storage
- Natural language date parsing ("tomorrow", "next week")
- Recurring task support
- Push notifications/reminders

## Technologies Used

- **Google ADK** - Agent Development Kit
- **Gemini 2.0 Flash** - LLM powering the agents
- **Python** - Implementation language

---

*Built for the 5-Day AI Agents Intensive Course with Google - Capstone Project*
