from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
import os

# Load environment variables from .env file
load_dotenv()


agent = Agent(
            model=Groq(model_name="llama-3.1-70b-versatile"),
            tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)],
            show_tool_calls=True,
            markdown=True,
            instructions=['Use tables to display the data']
        )

agent.print_response('Summarize and compare analyst recommendations and fundamentals for NVDA and APPL')
