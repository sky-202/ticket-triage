import asyncio

async def ask_model(text: str) -> str:
    """Stand-in model. Swap this one function for a real client in production."""
    # the abobe line in triple quotes is a docstring, which is a special kind of comment that describes what the function does. It can be accessed programmatically and is often used for documentation purposes.
    await asyncio.sleep(0.1)
    text = text.lower()
    if "charged" in text or "refund" in text:
        return '{"category": "billing", "priority": 4}'
    if "parcel" in text or "arrived" in text:
        return '{"category": "shipping", "priority": 3}'
    # a deliberate miss: plain text, not json, so the pipeline has to cope
    return "I am not sure how to sort this one."