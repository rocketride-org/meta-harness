"""Start agent.pipe on a RocketRide engine, ask one question, print the answer.

Needs ROCKETRIDE_URI and ROCKETRIDE_APIKEY (the engine), plus
ROCKETRIDE_OPENAI_KEY and ROCKETRIDE_ANTHROPIC_KEY (the two agents' models).
"""

import asyncio
import sys
from pathlib import Path

from rocketride import RocketRideClient
from rocketride.schema import Question

AGENT_FILE = Path(__file__).with_name("agent.pipe")


async def main(text: str) -> None:
    async with RocketRideClient() as client:
        result = await client.use(filepath=str(AGENT_FILE))
        token = result["token"]
        try:
            question = Question()
            question.addQuestion(text)
            response = await client.chat(token=token, question=question)
            print(response.get("answers"))
        finally:
            await client.terminate(token)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What is a meta-harness?"))
