import json
import discord
from discord import app_commands
from datetime import datetime

import os
from dotenv import load_dotenv

load_dotenv()

class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)

        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced!")

bot = MyBot()
start = datetime.now()
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.tree.command(name="uptime", description="Displays the uptime of the bot")
async def uptime(interaction: discord.Interaction):
    now = datetime.now()

    delta = now - start

    days = delta.days
    hours, remainder = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    await interaction.response.send_message(f"{days} days {hours} hours {minutes} minutes {seconds} seconds")

@bot.tree.command(name="bpm", description="Display the NL CS BPM leaderboard")
async def BPM(interaction: discord.Interaction):

    with open("completeCS.json", "r" ,encoding="utf-8") as f:
        data = json.load(f)

    topSpeedNL = data["Leaderboards"]["Top Speed NL"]

    desc = ""
    for i, p in enumerate(topSpeedNL, 1):
        name = p["Player"]
        bpm = p["BPM"]
        category = p["Category"]
        lvl = p["LV"]
        map = p["Map"]
        maplink = map.replace(" ", "%20")

        emoji = discord.utils.get(bot.emojis, name=f"lvl{lvl}")
        desc += (
        f"**{i}. {name}**"
        f"  {bpm} BPM | {category}\n"
        f"  {emoji} | *[{map}](https://beatsaver.com/?q={maplink})*\n\n"
    )

    embed = discord.Embed(
        title="NL CS BPM leaderboard",
        description=desc
    )

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="cpp", description="Display the NL CS cpp leaderboard")
async def points(interaction: discord.Interaction):
    with open("completeCS.json", "r" ,encoding="utf-8") as f:
        data = json.load(f)
    
    cpp = data["Leaderboards"]["Players Leaderboard"]

    desc = ""
    for i, p in enumerate(cpp, 1):
        name = p["Player"]
        CPP = p["CPP"]
        CPP = f"{CPP:,}".replace(",", ".")
        lvl = p["LV"]
        type_ = p["Type"]
        passes = p["Passes"]

        emoji = discord.utils.get(bot.emojis, name=f"lvl{lvl}")

        desc += (
            f"**{i}. {name}** {CPP} CPP | Passes: {passes} | {emoji} | {type_}\n"
        )

    embed = discord.Embed(
        title="NL CS cpp leaderboard",
        description=desc
    )

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="get-level", description="Find each player that has the level you enter(20-32)")
async def get_level(interaction: discord.Interaction, level: app_commands.Range[int, 20, 32]):
    with open("completeCS.json", "r" ,encoding="utf-8") as f:
        data = json.load(f)

    lvls = data["LV leaderboards"]

    
    if level <= 24:
        d = lvls["LV 20 to 24"]
    elif level >= 25 and level <= 29:
        d = lvls["LV 25 to 29"]
    elif level >= 30:
        d = lvls["LV 30 to 34"]

    players = ""
    total = 0
    for p in d:
        if p["LV"] == level:
            players += f"{p["Player"]}\n"
            total += 1

    pass_dates = ""
    for date in d:
        if date["LV"] == level:
            if date["First pass date"]:
                pass_dates += f"{date["First pass date"]}\n"
            else:
                pass_dates += "?\n"

    first_pass_maps = ""
    for f in d:
        if f["LV"] == level:
            if f["First pass map"]:
                mapName = f["First pass map"]
                if len(mapName) > 30:
                    first_pass_maps += f"{mapName[:30]}...\n"
                else:
                    first_pass_maps += f"{f["First pass map"]}\n"
            else:
                first_pass_maps += "?\n"

    emoji = discord.utils.get(bot.emojis, name=f"lvl{level}")

    embed = discord.Embed(
        title=f"All NL CS players with level {level}"
    )
    embed.add_field(
        name="Players",
        value=players,
        inline=True
    )
    embed.add_field(
        name="Pass date",
        value=pass_dates,
        inline=True
    )
    embed.add_field(
        name="First pass map",
        value=first_pass_maps,
        inline=True
    )
    embed.set_thumbnail(url=emoji.url) # type: ignore
    embed.set_footer(text=f"Total players: {total}")

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="first-clears", description="Get all of the first clears of NLCS")
async def first_clears(interaction: discord.Interaction):
    with open("completeCS.json", "r" ,encoding="utf-8") as f:
        data = json.load(f)
    
    clears = data["Leaderboards"]["First Clears"]

    desc = ""
    for c in clears:
        lvl = c["LV"]
        date = c["Date"]
        player = c["Player"]
        map = c["Map"]
        category = c["Category"]
        total_players = c["Total Players"]

        maplink = map.replace(" ", "%20")
        emoji = discord.utils.get(bot.emojis, name=f"lvl{lvl}")

        desc += (
            f"{emoji} {player} | {date}"
            f"[{map}](https://beatsaver.com/?q={maplink}) | {category}\n"
            f"Total players: {total_players}\n"
        )

    embed = discord.Embed(
        title="First clears NLCS",
        description=desc
    )
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="category", description="Display the category leaderboard")
async def category(interaction: discord.Interaction):
    with open("completeCS.json", "r" ,encoding="utf-8") as f:
        data = json.load(f)
        
    passes = data["Leaderboards"]["Category Leaderboard"]

    desc = ""

    for p in passes:
        type = p["Category"]
        player = p["Player"]
        lvl = p["LV"]
        map = p["Map"]
        date = p["Date"]

        mapLink = map.replace(" ", "%20")

        emoji = discord.utils.get(bot.emojis, name=f"lvl{lvl}")
        desc += (
            f"{type}: {player} {emoji} "
            f"[{map}](https://beatsaver.com/?q={mapLink}) | {date}\n"
        )

    embed=discord.Embed(
        title="Category leaderboard",
        description=desc
    )

    await interaction.response.send_message(embed=embed)

bot.run(os.getenv('TOKEN')) # type: ignore