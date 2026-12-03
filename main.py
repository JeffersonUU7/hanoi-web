import asyncio
from ui.gui import HanoiGUI


async def main():
    await HanoiGUI().run_async()

asyncio.run(main())
