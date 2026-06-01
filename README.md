# Phidata AI Agents — Finance & Web Multi-Agent System

> A collection of AI agents built with the Phidata framework and Groq's Llama 3.1 70B, featuring real-time stock analysis, web search, and a coordinated multi-agent team for financial research.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Phidata](https://img.shields.io/badge/Phidata-Agent%20Framework-blueviolet)
![Groq](https://img.shields.io/badge/Groq-Llama%203.1%2070B-orange)
![YFinance](https://img.shields.io/badge/Tools-YFinance%20%7C%20DuckDuckGo-green)

---

## Overview

This project demonstrates how to build agentic AI systems using the **Phidata** framework. Agents are equipped with real-world tools — live stock data from Yahoo Finance and web search via DuckDuckGo — and powered by **Groq's ultra-fast Llama 3.1 70B** inference.

The most advanced component is a **multi-agent team** where a Web Agent and a Finance Agent collaborate under a Team Orchestrator to answer complex financial research queries.

---

## Agents

### `finance_agent.py` — Finance Research Agent
A standalone agent with access to live financial data tools:

```python
agent = Agent(
    model=Groq(model_name="llama-3.1-70b-versatile"),
    tools=[YFinanceTools(
        stock_price=True,
        analyst_recommendations=True,
        stock_fundamentals=True
    )],
    instructions=['Use tables to display the data']
)
```

**Example query:** *"Summarize and compare analyst recommendations and fundamentals for NVDA and AAPL"*

**Outputs:** Formatted markdown tables with P/E ratios, EPS, revenue, analyst buy/sell/hold ratings.

---

### `team_agent.py` — Multi-Agent Financial Research Team

Three agents coordinated by a Team Orchestrator:

```
User Query
    │
    ▼
Team Orchestrator (Llama 3.1 70B)
    ├── Web Agent ──── DuckDuckGo (live web search + sources)
    └── Finance Agent ─ YFinance (stock price, fundamentals, analyst ratings)
```

| Agent | Tools | Responsibility |
|---|---|---|
| **Web Agent** | DuckDuckGo | Fetches latest news, context, and cited sources |
| **Finance Agent** | YFinanceTools | Pulls live stock data, fundamentals, analyst recommendations |
| **Team Agent** | Web + Finance | Orchestrates both, produces a unified formatted report |

**Example query:** *"Summarize and compare detailed analyst recommendations and fundamentals for NVDA and AMD"*

---

### `groq_agent.py` — Base Groq Agent
Minimal agent setup — useful as a starting template for any Groq + Phidata integration.

---

## Tech Stack

| Component | Tool |
|---|---|
| Agent Framework | [Phidata](https://www.phidata.com/) |
| LLM | Groq — Llama 3.1 70B Versatile |
| Financial Data | YFinanceTools (stock price, fundamentals, analyst ratings) |
| Web Search | DuckDuckGo |
| API Key Management | python-dotenv |

---

## Getting Started

### 1. Clone and install
```bash
git clone https://github.com/Amanbatra03/phidata-ai-agents
cd phidata-ai-agents
pip install -r requirements.txt
```

### 2. Set up API keys
Create a `.env` file:
```env
GROQ_API_KEY=your_groq_api_key_here
PHI_API_KEY=your_phidata_api_key_here   # optional
```

Get a free Groq API key at [console.groq.com](https://console.groq.com)

### 3. Run an agent

```bash
# Finance agent — compare stocks
python finance_agent.py

# Multi-agent team — web + finance research
python team_agent.py

# Base Groq agent
python groq_agent.py
```

---

## Why Phidata?

Phidata provides a clean abstraction for building tool-using agents:
- **Tools** are first-class: `YFinanceTools`, `DuckDuckGo`, and dozens more plug in directly
- **Multi-agent teams** are declared with a simple `team=[agent1, agent2]` parameter
- **`show_tool_calls=True`** makes every tool call visible — great for debugging and demos
- **`markdown=True`** formats all output cleanly for terminal display

---

## Skills Demonstrated

- **Phidata agent framework** — tool-equipped agents with structured output
- **Multi-agent orchestration** — team architecture with specialist sub-agents
- **Real-time financial data** — live stock prices, analyst ratings, fundamentals via YFinance
- **Groq LLM inference** — ultra-fast Llama 3.1 70B for agent reasoning
- **Tool composition** — combining web search + financial APIs in a single agent response
