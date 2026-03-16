import discord
from discord.ext import commands
from discord import app_commands

class client(commands.Bot):
    async def on_ready(self):
        print(f"Logged in a as {self.user}")

        try:
            guild=discord.Object(id=1367503822095777923)
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {guild.id}')
        except Exception as e:
            print(f'Error syncing commands: {e}')

    async def on_message(self, message):
        if message.author == self.user:
            return
        
        if message.content.starwish('hello'):
            await message.channel.send(f"hi there {message.author}")
    
    async def on_reaction_add(self, reaction, user):
        await reaction.message.channel.send("you reacted")


intents = discord.Intents.default()
intents.message_content = True
client = client(command_prefix="!", intents=intents)

Guild_id=discord.Object(id=1367503822095777923)

@client.tree.command(name="nihao", description="say ni hao", guild=Guild_id)
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"OMG i worked {interaction.user.mention}! this is good!")
    ephemeral=True
@client.tree.command(name="wait", description="OMG", guild=Guild_id)
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"WHAT DA HEEELLL👏EL QUE👏 QUERIA 👏EL QUE👏 QUERIA WAAZAAAAAAAAA💥")
    ephemeral=True

client.run('discord token')