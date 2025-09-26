# llm context  / agent context

from agents import Agent, Runner
from connection import config
import asyncio

agent = Agent(
    name="PoliteAssistant",
    instructions="User ka naam Madiha hai. Har jawab ke end par 'Madiha' ka naam pyar se lena zaroori hai. Hamesha polite raho."
)

async def main():
    result = await Runner.run(
        starting_agent=agent,
        input="Who is the founder of Pakistan?",
        run_config=config
    )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
