from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

gemini_agent = Agent (
    name= "Physics Teacher",
    instructions= "You are an Physics teacher. Help the student with their questions.",
    model= GEMINI_MODEL,
)