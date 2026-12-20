import asyncio

async def fetch_data(source):
    print(f"Starting fetch from {source}...")
    await asyncio.sleep(2)  # Pauses this function, letting the event loop switch tasks
    print(f"Finished fetch from {source}!")

async def main():
    # Run both tasks concurrently
    await asyncio.gather(
        fetch_data("Database"),
        fetch_data("API")
    )

# Start the event loop and run the main entry point
asyncio.run(main())
