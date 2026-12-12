import asyncio

async def run_bounded(items, handler, workers=3, queue_size=10):
    """Cheklangan navbat va cheklangan sondagi ishchilar."""
    queue, results = asyncio.Queue(queue_size), []

    async def worker():
        while True:
            item = await queue.get()
            try:
                results.append((item, await asyncio.wait_for(handler(item), 2), None))
            except Exception as error:
                results.append((item, None, error))
            finally:
                queue.task_done()

    tasks = [asyncio.create_task(worker()) for _ in range(workers)]
    for item in items:
        await queue.put(item)
    await queue.join()
    for task in tasks:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    return results
