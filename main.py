import asyncio

from agents import Runner

from serendib.agents.concierge import concierge_agent
from serendib.config import check_keys
from serendib.db import get_db, ping_db
from serendib.memory import get_session


async def chat():
    check_keys()
    await ping_db()

    customer_id = input("Your email (used as your customer ID): ").strip().lower()
    session = get_session(customer_id)
    print("\n🌴 Serendib Journeys Concierge: type 'exit' to quit, '/reset' to forget this chat.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            break
        if user_input == "/reset":
            await session.clear_session()
            print("🧹 Conversation history cleared.\n")
            continue

        result = await Runner.run(concierge_agent, user_input, session=session)
        print(f"Concierge: {result.final_output}\n")

    await get_db().client.close()


if __name__ == "__main__":
    asyncio.run(chat())