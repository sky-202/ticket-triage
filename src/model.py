# import asyncio

# async def ask_model(text: str) -> str:
#     """Stand-in model. Swap this one function for a real client in production."""
#     # the abobe line in triple quotes is a docstring, which is a special kind of comment that describes what the function does. It can be accessed programmatically and is often used for documentation purposes.
#     await asyncio.sleep(0.1)
#     text = text.lower()
#     if "charged" in text or "refund" in text:
#         return '{"category": "billing", "priority": 4}'
#     if "parcel" in text or "arrived" in text:
#         return '{"category": "shipping", "priority": 3}'
#     # a deliberate miss: plain text, not json, so the pipeline has to cope
#     return "I am not sure how to sort this one."

import os

from openai import AsyncOpenAI  # type: ignore[reportMissingImports]

# groq speaks the openai api, so the same client works against its url
client = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)
INSTRUCTIONS = ("Sort the support ticket into billing, shipping or other, with a priority "
                'from 1 (low) to 5 (urgent). Reply with JSON only, like {"category": "billing", "priority": 4}.')


async def ask_model(text: str) -> str:
    reply = await client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "system", "content": INSTRUCTIONS},
                  {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content