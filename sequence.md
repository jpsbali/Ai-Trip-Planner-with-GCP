# Sequence Diagram

The following diagram illustrates the execution flow when a user generates a travel plan.

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit App (app.py)
    participant Planner as TravelPlanner (src/core)
    participant Agent as Travel Agent (src/agents)
    participant LLM as Groq API (Llama-3)
    participant Tools as Search Tools (Tavily/Serper)

    User->>UI: Enters Trip Details (City, Days, Interests)
    User->>UI: Clicks "Generate Itinerary"
    
    activate UI
    UI->>Planner: Instantiate TravelPlanner()
    UI->>Planner: create_itinerary(city, days, ...)
    
    activate Planner
    Planner->>Planner: Format User Prompt
    Planner->>Agent: agent.invoke(messages)
    
    activate Agent
    Agent->>LLM: Send System Prompt + User Prompt
    LLM->>Agent: Request Tool Execution (if needed)
    Agent->>Tools: Query Search APIs
    Tools-->>Agent: Return Search Results
    Agent->>LLM: Send Search Results
    LLM-->>Agent: Generate Final Itinerary Text
    Agent-->>Planner: Return Final Answer
    deactivate Agent
    
    Planner-->>UI: Return Formatted Itinerary
    deactivate Planner
    
    UI->>User: Display Itinerary
    deactivate UI
```