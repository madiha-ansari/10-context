# local context

from agents import Agent, Runner, function_tool, RunContextWrapper
import asyncio
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    return f"User {wrapper.context.name} is 25 years old."

async def main():
    user_info = UserInfo(name="Alice", uid=101)

    agent = Agent[UserInfo](
        name="Assistant",
        instructions="Use the `fetch_user_age` tool to get the user's age.",
        tools=[fetch_user_age],
    )

    result = await Runner.run(
        starting_agent=agent,
        input="What is the age of the user?",
        context=user_info,
    )
    
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

# import os
# print("API KEY:", os.getenv("OPENAI_API_KEY"))
