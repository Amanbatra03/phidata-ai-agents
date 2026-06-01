from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
import os

# Load environment variables from .env file
load_dotenv()


web_agent = Agent(
    name='Web Agent',
    model=Groq(model_name="llama-3.1-70b-versatile"),
    tools=[DuckDuckGo()],
    show_tool_calls=True,
    markdown=True,
    instructions='Always use the sources to answer the question'
)

finance_agent = Agent(
            name='Finance Agent',
            model=Groq(model_name="llama-3.1-70b-versatile"),
            tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, stock_fundamentals=True)],
            show_tool_calls=True,
            markdown=True,
            instructions=['Use tables to display the data']
        )

team_agent = Agent(
    name='Team Agent',
    model=Groq(model_name="llama-3.1-70b-versatile"),
    team=[web_agent, finance_agent],
    markdown=True,
    instructions=['Use formatted tables to display the data', 'Always use include sources']
)

# Call the agent
team_agent.print_response('Summarize and compare detailed analyst recommendations and fundamentals for NVDA and AMD')
