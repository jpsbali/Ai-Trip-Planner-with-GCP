# System Architecture - AI Travel Itinerary Planner

## Overview
The AI Travel Itinerary Planner is a Python-based application designed to generate personalized travel schedules. It utilizes a Streamlit frontend for user interaction and a LangChain-based backend powered by Groq's Llama-3 model to process natural language requests and retrieve real-time travel data.

## Technology Stack

| Component | Technology | Description |
|-----------|------------|-------------|
| **Frontend** | Streamlit | Web interface for data entry and result display. |
| **Orchestration** | LangChain | Framework for managing LLM chains, agents, and tools. |
| **LLM Provider** | Groq | High-performance inference engine hosting Llama-3 models. |
| **Search Tools** | Tavily, Serper | External APIs for fetching real-time travel information. |
| **Environment** | Python 3.x | Core programming language. |

## Component Design

### 1. Presentation Layer (`app.py`)
- **Responsibility**: Renders the UI, captures user inputs (City, Days, Interests, Style, Pace), and displays the generated itinerary.
- **Interaction**: Instantiates `TravelPlanner` and calls `create_itinerary`.

### 2. Core Logic Layer (`src/core/planner.py`)
- **Responsibility**: Acts as the bridge between the UI and the AI Agent.
- **Functionality**: 
  - Formats raw user inputs into a structured prompt.
  - Manages the conversation state (stateless execution per request).
  - Handles exceptions and logging.

### 3. Agent Layer (`src/agents/travel_agent.py`)
- **Responsibility**: Configures the AI Agent.
- **Configuration**:
  - Initializes the Chat Model (`groq:llama-3.3-70b-versatile`).
  - Defines the `SYSTEM_PROMPT` (Persona: Expert AI Travel Planner).
  - Binds tools (`tavily_search_tool`, `google_serper_search_tool`) to the agent.

### 4. Tooling Layer (`src/tools/`)
- **Responsibility**: Interfaces with external APIs.
- **Tools**:
  - `tavily_search_tool`: For general web search.
  - `google_serper_search_tool`: For Google search results (likely for specific places/events).

## Directory Structure
- `app.py`: Entry point.
- `src/core/`: Business logic.
- `src/agents/`: AI configuration.
- `src/tools/`: External integrations.