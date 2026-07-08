# test_agent_smoke.py
import asyncio

from dotenv import load_dotenv
load_dotenv()

from google.adk.runners import InMemoryRunner
from google.genai import types

from research_agent.agent import root_agent

APP_NAME = "research_agent_test"


async def main():
    runner = InMemoryRunner(agent=root_agent, app_name=APP_NAME)

    session = await runner.session_service.create_session(
        app_name=APP_NAME,
        user_id="test_user",
    )

    user_message = types.Content(
        role="user",
        parts=[types.Part(text="What is Retrieval-Augmented Generation?")],
    )

    final_text = ""
    async for event in runner.run_async(
        user_id="test_user",
        session_id=session.id,
        new_message=user_message,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            final_text = event.content.parts[0].text

    assert len(final_text) > 50, "Response looks too short or empty"
    print("SMOKE TEST PASSED. Response preview:\n")
    print(final_text[:500])


if __name__ == "__main__":
    asyncio.run(main())