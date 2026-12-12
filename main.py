import asyncio
from agents import Agent, Runner
from serendib.config import MODEL, check_keys
from serendib.db import ping_db


async def main():
    check_keys()
    await ping_db()
    print("✅ Connected to MongoDB Atlas")

    agent = Agent(
        name="Setup Check",
        instructions="Reply in one short, friendly sentence.",
        model=MODEL,
    )
    result = await Runner.run(agent, "Say hello to Serendib Journeys.")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())