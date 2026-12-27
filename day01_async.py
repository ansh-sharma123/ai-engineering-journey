import asyncio, time

async def fake_llm_call(prompt):
    await asyncio.sleep(2)  # pretend to wait for the model
    return f"Answer to: {prompt}"

async def main():
    prompts = ["What is AI?", "What is an API?", "What is asyncio?"]

    start = time.perf_counter()
    for p in prompts:
        await fake_llm_call(p)
    print(f"One by one: {time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    await asyncio.gather(*(fake_llm_call(p) for p in prompts))
    print(f"Concurrent: {time.perf_counter() - start:.1f}s")

asyncio.run(main())
