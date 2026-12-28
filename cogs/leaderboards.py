import discord
from discord.ext import commands
from services import leaderboards
from utils.helpers import fetch_username

class BoardCog(commands.Cog):

    def __init__(self, bot): 
        self.bot = bot
    
    board = discord.SlashCommandGroup("leaderboard", "Check leaderboards.")
    
    @board.command(description='Check who is in danger of losing their streak!')
    async def danger(self, ctx):
        danger_board = leaderboards.get_in_danger()
        
        await ctx.defer()
        # Get usernames for ids
        danger_board['users'] = [await fetch_username(self.bot, user) for user in danger_board['users']]
        
        output = []
        for i in range(len(danger_board['users'])):
            output.append(
                f"""{i+1}. **{danger_board['users'][i]}**
                \nDay `{danger_board['streak_num'][i]}`""")
        
        if not output:
            embed = discord.Embed(
                title=f'Streaks Danger Leaderboard',
                description=f'No users in danger of losing their streaks!'
            )
            
        else:
            embed = discord.Embed(
                title=f'Streaks Danger Leaderboard',
                description=f'Users in danger of losing their streaks!'
            )
            
            if len(output) > 1:
                output = "\n".join(output)
            else:
                output = output[0]
                
            embed.add_field(
                name='',
                value=(
                    output
                )
            )
            
        await ctx.respond(embed=embed)
        
def setup(bot):
    bot.add_cog(BoardCog(bot))