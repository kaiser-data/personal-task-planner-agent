# Personal Task Planner Agent

## Subtitle
A conversational AI assistant that helps you manage tasks and plan your day using multi-agent orchestration

---

## Track
**Concierge Agents**

---

## Problem Statement

Managing daily tasks and staying productive is a universal challenge. People often forget important tasks, struggle to prioritize, and don't allocate time effectively. Traditional task management apps require manual input and don't provide intelligent scheduling assistance.

## Solution

The Personal Task Planner Agent is a conversational AI system that allows users to manage their tasks through natural language. Instead of clicking through forms, users simply tell the agent what they need to do, and it handles task creation, organization, and scheduling suggestions automatically.

**Key capabilities:**
- Add, view, and complete tasks through conversation
- Automatic task categorization and prioritization
- Intelligent time-blocking suggestions based on priority
- Daily productivity summaries
- Stateful conversations that remember context

## Architecture

The system uses a hierarchical multi-agent architecture:

```
            +-------------------+
            |   Orchestrator    |
            |   (Root Agent)    |
            +--------+----------+
                     |
        +------------+------------+
        |                         |
+-------v-------+       +---------v-------+
| Task Manager  |       |    Planner      |
| (Sub-Agent)   |       |  (Sub-Agent)    |
+---------------+       +-----------------+
| - add_task    |       | - daily_summary |
| - get_tasks   |       | - time_blocks   |
| - complete    |       | - datetime      |
+---------------+       +-----------------+
```

The **Orchestrator** receives user requests and routes them to the appropriate specialist agent. The **Task Manager** handles CRUD operations on tasks, while the **Planner** provides summaries and scheduling suggestions.

## Features Demonstrated

This project demonstrates **4 key concepts** from the 5-Day AI Agents Intensive Course:

| Feature | Course Day | Implementation |
|---------|------------|----------------|
| **Multi-agent system** | Day 1 | Orchestrator delegates to Task Manager and Planner sub-agents |
| **Custom Tools** | Day 2 | 6 Python functions (add_task, get_tasks, complete_task, get_daily_summary, suggest_time_blocks, get_current_datetime) |
| **Sessions & Memory** | Day 3 | InMemorySessionService maintains conversation state across turns |
| **Observability** | Day 4 | Structured logging with tool call tracing and chat interaction markers |

### Custom Tools Detail

The agent has 6 custom tools built as Python functions:

1. **get_current_datetime** - Provides temporal context for scheduling
2. **add_task** - Creates tasks with name, priority (low/medium/high/urgent), category, and due date
3. **get_tasks** - Retrieves tasks with optional filtering by category, priority, or status
4. **complete_task** - Marks tasks as done with completion timestamp
5. **get_daily_summary** - Generates productivity metrics (pending, completed, high-priority counts)
6. **suggest_time_blocks** - Creates a priority-ordered schedule with time allocations

### Observability Implementation

The agent uses Python's logging module with structured format:
```
2024-12-01 10:30:45 - TaskPlannerAgent - INFO - [TOOL] add_task called: Finish project
2024-12-01 10:30:46 - TaskPlannerAgent - INFO - [CHAT] Agent response received
```

## Example Conversation

```
User: Hi! What can you help me with?
Agent: Hello! I'm your Personal Task Planner. I can help you manage
       your tasks and plan your day productively.

User: Add a task: Finish capstone project, priority high, category work
Agent: Done! I've added "Finish capstone project" as a high priority
       work task.

User: Add a task: Buy groceries, priority medium
Agent: Added "Buy groceries" as a medium priority task.

User: Give me a daily summary
Agent: You have 2 pending tasks. 1 is high priority. Would you like
       me to suggest time blocks?

User: Yes please
Agent: Here's your suggested schedule:
       - 09:00-10:00: Finish capstone project (high, 60 min)
       - 10:00-10:30: Buy groceries (medium, 30 min)

User: Mark task 1 as complete
Agent: "Finish capstone project" has been marked as completed!
```

## Value Delivered

This agent provides value by:

1. **Reducing friction** - No forms to fill, just natural conversation
2. **Intelligent prioritization** - High-priority tasks get more time and earlier slots
3. **Context awareness** - Remembers your tasks across the conversation
4. **Productivity insights** - Daily summaries show progress at a glance

## Technologies Used

- **Google ADK** - Agent Development Kit for multi-agent orchestration
- **Gemini 2.0 Flash** - Fast, capable LLM powering the agents
- **Python 3.10+** - Implementation language
- **InMemorySessionService** - Session state management

## Future Improvements

- Google Calendar integration for real scheduling
- Persistent storage with SQLite/PostgreSQL
- Natural language date parsing ("due tomorrow")
- Recurring task support
- Mobile push notifications

---

*Built for the 5-Day AI Agents Intensive Course with Google - Capstone Project*
