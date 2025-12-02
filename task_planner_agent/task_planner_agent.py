"""
Personal Task Planner Agent
============================
A multi-agent system for personal task planning and productivity.

Features demonstrated (from 5-Day AI Agents Intensive Course):
1. Multi-agent system (orchestrator + specialist agents)
2. Custom tools (Python functions as agent tools)
3. Sessions & Memory (stateful conversations)
4. Observability (logging and tracing)

Track: Concierge Agents
"""

import asyncio
import datetime
import logging
from typing import Optional

# Google ADK imports (based on official documentation)
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# ============================================================================
# FEATURE 1: OBSERVABILITY - Logging Setup
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("TaskPlannerAgent")

# ============================================================================
# FEATURE 2: CUSTOM TOOLS - Python Functions as Agent Tools
# ============================================================================

# In-memory task storage (simulating a database)
task_database: dict[str, list[dict]] = {}


def get_current_datetime() -> dict:
    """
    Get the current date and time for task scheduling.

    Returns:
        dict: Current date, time, day of week, and ISO timestamp.
    """
    now = datetime.datetime.now()
    logger.info("[TOOL] get_current_datetime called")
    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M"),
        "day_of_week": now.strftime("%A"),
        "timestamp": now.isoformat()
    }


def add_task(
    task_name: str,
    priority: str = "medium",
    due_date: Optional[str] = None,
    category: str = "general"
) -> dict:
    """
    Add a new task to the task list.

    Args:
        task_name: Name or description of the task.
        priority: Priority level - low, medium, high, or urgent.
        due_date: Optional due date in YYYY-MM-DD format.
        category: Task category - work, personal, health, learning, or general.

    Returns:
        dict: Confirmation with task details.
    """
    user_id = "default_user"  # Simplified for demo
    logger.info(f"[TOOL] add_task called: {task_name}")

    if user_id not in task_database:
        task_database[user_id] = []

    task = {
        "id": len(task_database[user_id]) + 1,
        "name": task_name,
        "priority": priority,
        "due_date": due_date,
        "category": category,
        "status": "pending",
        "created_at": datetime.datetime.now().isoformat()
    }

    task_database[user_id].append(task)

    return {
        "success": True,
        "message": f"Task '{task_name}' added successfully",
        "task": task
    }


def get_tasks(
    category: Optional[str] = None,
    priority: Optional[str] = None,
    status: Optional[str] = None
) -> dict:
    """
    Retrieve tasks with optional filtering.

    Args:
        category: Filter by category (optional).
        priority: Filter by priority (optional).
        status: Filter by status - pending or completed (optional).

    Returns:
        dict: List of tasks matching the criteria.
    """
    user_id = "default_user"
    logger.info(f"[TOOL] get_tasks called")

    if user_id not in task_database:
        return {"tasks": [], "count": 0, "message": "No tasks found"}

    tasks = task_database[user_id].copy()

    # Apply filters
    if category:
        tasks = [t for t in tasks if t["category"] == category]
    if priority:
        tasks = [t for t in tasks if t["priority"] == priority]
    if status:
        tasks = [t for t in tasks if t["status"] == status]

    return {
        "tasks": tasks,
        "count": len(tasks),
        "message": f"Found {len(tasks)} task(s)"
    }


def complete_task(task_id: int) -> dict:
    """
    Mark a task as completed.

    Args:
        task_id: ID of the task to complete.

    Returns:
        dict: Confirmation of task completion.
    """
    user_id = "default_user"
    logger.info(f"[TOOL] complete_task called: task {task_id}")

    if user_id not in task_database:
        return {"success": False, "message": "No tasks found"}

    for task in task_database[user_id]:
        if task["id"] == task_id:
            task["status"] = "completed"
            task["completed_at"] = datetime.datetime.now().isoformat()
            return {
                "success": True,
                "message": f"Task '{task['name']}' marked as completed",
                "task": task
            }

    return {"success": False, "message": f"Task {task_id} not found"}


def get_daily_summary() -> dict:
    """
    Get a summary of all tasks.

    Returns:
        dict: Summary with pending, completed, and high-priority task counts.
    """
    user_id = "default_user"
    logger.info("[TOOL] get_daily_summary called")

    if user_id not in task_database:
        return {
            "total_tasks": 0,
            "pending": 0,
            "completed": 0,
            "high_priority_pending": 0,
            "message": "No tasks found. Start by adding some tasks!"
        }

    tasks = task_database[user_id]
    pending = [t for t in tasks if t["status"] == "pending"]
    completed = [t for t in tasks if t["status"] == "completed"]
    high_priority = [t for t in pending if t["priority"] in ["high", "urgent"]]

    return {
        "total_tasks": len(tasks),
        "pending": len(pending),
        "completed": len(completed),
        "high_priority_pending": len(high_priority),
        "pending_tasks": pending,
        "message": f"You have {len(pending)} pending task(s), {len(high_priority)} are high priority"
    }


def suggest_time_blocks() -> dict:
    """
    Suggest time blocks for pending tasks based on priority.

    Returns:
        dict: Suggested schedule with time blocks for each task.
    """
    user_id = "default_user"
    logger.info("[TOOL] suggest_time_blocks called")

    if user_id not in task_database:
        return {"suggestions": [], "message": "No tasks to schedule"}

    pending = [t for t in task_database[user_id] if t["status"] == "pending"]

    # Sort by priority
    priority_order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
    pending.sort(key=lambda x: priority_order.get(x["priority"], 2))

    # Generate time block suggestions
    suggestions = []
    current_hour = 9  # Start at 9 AM

    for task in pending:
        duration = 60 if task["priority"] in ["urgent", "high"] else 30
        end_minutes = duration if duration < 60 else 0
        end_hour = current_hour if duration < 60 else current_hour + 1
        suggestions.append({
            "task": task["name"],
            "task_id": task["id"],
            "priority": task["priority"],
            "suggested_time": f"{current_hour:02d}:00 - {end_hour:02d}:{end_minutes:02d}",
            "duration_minutes": duration
        })
        current_hour += 1
        if current_hour > 17:  # Stop at 5 PM
            break

    return {
        "suggestions": suggestions,
        "message": f"Generated {len(suggestions)} time block suggestion(s)"
    }


# ============================================================================
# FEATURE 3: MULTI-AGENT SYSTEM - Specialist Agents
# ============================================================================

# Task Manager Agent - handles task CRUD operations
task_manager_agent = Agent(
    name="task_manager",
    model="gemini-2.0-flash",
    description="Specialist agent for managing tasks - adding, viewing, and completing tasks.",
    instruction="""You are a Task Manager specialist. Your role is to:
- Add new tasks when users want to create them
- Retrieve and display tasks based on user queries
- Mark tasks as complete when requested
- Always confirm actions with the user

Use the add_task, get_tasks, and complete_task tools.
Be concise and helpful.""",
    tools=[add_task, get_tasks, complete_task]
)

# Planning Agent - handles scheduling and summaries
planning_agent = Agent(
    name="planner",
    model="gemini-2.0-flash",
    description="Specialist agent for planning and scheduling tasks throughout the day.",
    instruction="""You are a Planning specialist. Your role is to:
- Provide daily summaries of tasks
- Suggest optimal time blocks for tasks
- Help users prioritize their work
- Give productivity tips

Use the get_current_datetime, get_daily_summary, and suggest_time_blocks tools.
Be encouraging and help users stay productive.""",
    tools=[get_current_datetime, get_daily_summary, suggest_time_blocks]
)

# ============================================================================
# MAIN ORCHESTRATOR AGENT
# ============================================================================

# Root orchestrator that delegates to specialist agents
root_agent = Agent(
    name="task_planner_orchestrator",
    model="gemini-2.0-flash",
    description="Personal Task Planner - helps you organize and plan your day.",
    instruction="""You are a friendly Personal Task Planner assistant. You help users:

1. MANAGE TASKS: Create, view, and complete tasks
   - Delegate to 'task_manager' for adding/viewing/completing tasks

2. PLAN THEIR DAY: Get summaries and schedule suggestions
   - Delegate to 'planner' for summaries and time block suggestions

GUIDELINES:
- Be friendly, concise, and helpful
- Always confirm what the user wants before taking action
- Provide clear summaries of what was done
- Encourage good productivity habits
- If unsure which agent to use, ask the user for clarification

Start by greeting the user and asking how you can help with their tasks today.""",
    sub_agents=[task_manager_agent, planning_agent],
    tools=[get_current_datetime]
)

# ============================================================================
# FEATURE 4: SESSIONS & MEMORY - Stateful Conversations
# ============================================================================

# Session service for maintaining conversation state
session_service = InMemorySessionService()

# Create a runner with session support
runner = Runner(
    agent=root_agent,
    app_name="task_planner",
    session_service=session_service
)


# ============================================================================
# MAIN INTERACTION FUNCTIONS
# ============================================================================

async def chat_async(
    user_input: str,
    user_id: str = "default_user",
    session_id: str = "default_session"
) -> str:
    """
    Process a user message and return the agent's response (async version).

    Args:
        user_input: The user's message.
        user_id: Unique identifier for the user.
        session_id: Session identifier for conversation continuity.

    Returns:
        str: The agent's response text.
    """
    logger.info(f"[CHAT] User ({user_id}): {user_input}")

    # Create or get session
    session = await session_service.get_session(
        app_name="task_planner",
        user_id=user_id,
        session_id=session_id
    )

    if session is None:
        session = await session_service.create_session(
            app_name="task_planner",
            user_id=user_id,
            session_id=session_id
        )

    # Create user message content
    user_content = types.Content(
        role="user",
        parts=[types.Part(text=user_input)]
    )

    # Run the agent and collect response
    response_text = ""
    async for event in runner.run_async(
        session=session,
        new_message=user_content
    ):
        if hasattr(event, 'content') and event.content:
            if hasattr(event.content, 'parts'):
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        response_text += part.text

    logger.info(f"[CHAT] Agent response received")
    return response_text


def chat(
    user_input: str,
    user_id: str = "default_user",
    session_id: str = "default_session"
) -> str:
    """
    Process a user message and return the agent's response (sync wrapper).

    Args:
        user_input: The user's message.
        user_id: Unique identifier for the user.
        session_id: Session identifier for conversation continuity.

    Returns:
        str: The agent's response text.
    """
    return asyncio.run(chat_async(user_input, user_id, session_id))


async def run_demo():
    """Run a demonstration conversation."""
    print("\n--- Running Demo Conversation ---\n")

    session_id = f"demo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

    demo_messages = [
        "Hi! What can you help me with?",
        "Add a task: Finish capstone project, priority high, category work",
        "Add a task: Buy groceries, priority medium, category personal",
        "Add a task: Exercise for 30 minutes, priority medium, category health",
        "Show me all my tasks",
        "Give me a daily summary",
        "Suggest time blocks for my tasks",
        "Mark task 1 as complete",
        "Give me an updated summary"
    ]

    for msg in demo_messages:
        print(f"You: {msg}")
        response = await chat_async(msg, session_id=session_id)
        print(f"Agent: {response}\n")
        print("-" * 40)


def main():
    """Main function to run the interactive task planner."""
    print("=" * 60)
    print("  Personal Task Planner Agent")
    print("  5-Day AI Agents Intensive Course - Capstone Project")
    print("=" * 60)
    print("\nFeatures demonstrated:")
    print("  1. Multi-agent system (orchestrator + specialists)")
    print("  2. Custom tools (task management functions)")
    print("  3. Sessions & Memory (stateful conversations)")
    print("  4. Observability (logging)")
    print("\nType 'quit' to exit, 'demo' for a demo conversation")
    print("-" * 60)

    session_id = f"session_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    user_id = "default_user"

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() == 'quit':
                print("\nGoodbye! Stay productive!")
                break

            if user_input.lower() == 'demo':
                asyncio.run(run_demo())
                continue

            response = chat(user_input, user_id, session_id)
            print(f"\nAgent: {response}")

        except KeyboardInterrupt:
            print("\n\nGoodbye! Stay productive!")
            break
        except Exception as e:
            logger.error(f"Error: {e}")
            print(f"\nSorry, something went wrong: {e}")


if __name__ == "__main__":
    main()
