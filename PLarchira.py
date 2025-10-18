import discord
from discord.ext import commands, tasks
from serpapi import GoogleSearch
import asyncio
import os
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

def get_premier_league_scores():
    params = {
        "engine": "google",
        "q": "Premier League scores",
        "api_key": os.getenv("6a127feecf5682494e4b6a9cc1c70154606ba018cfeb1de45afe0a4c47e83342")
    }
    search = GoogleSearch(params)
    results = search.get_dict()

    matches = []
    if "sports_results" in results:
        for match in results["sports_results"]["games"]:
            title = match.get("title", "Unknown Match")
            score = match.get("score", "N/A")
            status = match.get("status", "N/A")
            matches.append(f"{title} — {score} ({status})")
    return matches

@bot.event
async def on_ready():
    print(f"✅ บอทล็อกอินเป็น {bot.user}")
    check_scores.start()

@tasks.loop(minutes=5)
async def check_scores():
    channel_id = int(os.getenv("948594459191439431"))
    channel = bot.get_channel(channel_id)
    if not channel:
        print("⚠️ ไม่พบ Channel ID ตรวจสอบอีกครั้งนะครับ")
        return

    scores = get_premier_league_scores()
    if scores:
        message = "\n".join(scores)
        await channel.send(f"📊 อัปเดตผลพรีเมียร์ลีก:\n{message}")
    else:
        await channel.send("❌ ไม่พบข้อมูลการแข่งขันตอนนี้")

keep_alive()
bot.run(os.getenv("MTQyODgzOTcxMTYyNzE0OTM2Mw.Gglj0m.Efs4PliLrGmV7r2v4v6sIneC_3jgE-KxDG_FtM"))
