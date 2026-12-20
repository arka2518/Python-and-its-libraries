import asyncio

async def fetch_data(source):
    print(f"Starting fetch from {source}...")
    # Pauses this function, letting the event loop switch tasks
    await asyncio.sleep(2)
    print(f"Finished fetch from {source}.")

async def main():
    # Run both tasks concurrently
    await asyncio.gather(
        fetch_data("Database"),
        fetch_data("API"))

# Start the event loop and run the main entry point
asyncio.run(main())
