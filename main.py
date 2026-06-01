from groq_agent import create_agent

def main():
    try:
        # Get the agent
        agent = create_agent()
        if agent:
            # Use the agent
            response = agent.chat("write a poem about the future of Desi hip hop")
            print(response)
    except Exception as e:
        print(f"Error in main: {e}")

if __name__ == "__main__":
    main()
