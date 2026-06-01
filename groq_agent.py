from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
import os

# Load environment variables from .env file
load_dotenv()


agent = Agent(
            model=Groq(model_name="llama-3.1-70b-versatile")
        )

agent.print_response('write a poem about the future of Human Mind')
