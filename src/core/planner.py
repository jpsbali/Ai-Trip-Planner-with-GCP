from langchain_core.messages import HumanMessage, AIMessage
from src.agents.travel_agent import agent
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException

logger = get_logger(__name__)

class TravelPlanner:
    def __init__(self):
        logger.info("TravelPlanner initialized")

    def create_itinerary(
        self,
        city: str,
        days: int,
        interests: list[str],
        style: str,
        pace: str,
        month: str | None = None
    ):
        try:
            # Initialize messages list inside the method for stateless behavior.
            messages = []
            user_prompt = f"""
            Plan a {days}-day trip to {city}

            Interests: {', '.join(interests)}
            Travel Style: {style}
            Pace: {pace}
            Month: {month or 'Any'}

            Provide a detailed itinerary.
            """

            messages.append(HumanMessage(content=user_prompt))

            response = agent.invoke({
                "messages": messages
            })

            final_answer = response["messages"][-1].content

            return final_answer

        except Exception as e:
            logger.error(f"Planner error: {e}")
            raise CustomException("Failed to generate itinerary", e)
