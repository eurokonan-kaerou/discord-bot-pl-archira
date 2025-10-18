from aiohttp import web
import asyncio

async def handle(request):
    return web.Response(text="Bot is alive!")

async def run_web():
    app = web.Application()
    app.add_routes([web.get("/", handle)])
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", 10000)
    await site.start()
    print("🌐 Web server running on port 10000")

def keep_alive():
    asyncio.get_event_loop().create_task(run_web())