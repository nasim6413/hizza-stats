import discord
from discord.ext import commands
from discord.commands import Option
from services import stats
from utils.helpers import validate_user
from utils.enums import STREAK_STATUS

class UserCog(commands.Cog):

    def __init__(self, bot): 
        self.bot = bot
        
    @discord.slash_command(description='Learn more about your Hizza activity!')
    async def stats(
        self, 
        ctx, 
        user = Option(discord.Member, 
                     "Pick a user", 
                     required=False,
                     default=None)
        ):
        
        # User validation
        user = user or ctx.user
            
        if not await validate_user(user):
            await ctx.respond("User does not have a Hizza account!", ephemeral=True)
            return
            
        await ctx.defer()
        
        # Retrieve user data
        avatar_url = user.display_avatar.url
        user_name = user.display_name
        
        if user.colour != discord.Colour.default():
            embed_colour = user.colour.value
        else:
            embed_colour = discord.Color.from_rgb(52, 152, 219)

        balance_results = stats.get_user_balance(str(user.id))
        coin_results = stats.get_coin_results(str(user.id))
        challenge_results = stats.get_challenge_results(str(user.id))
        roulette_results = stats.get_roulette_results(str(user.id))
        
        # Creating embed
        embed = discord.Embed(
                title=f'Hizza Stats: {user_name}',
                description=f'Balance: `{balance_results["Balance"]:,}` || Streak: `{balance_results["Streak"]:,}` {STREAK_STATUS[balance_results["StreakDanger"]]}',
                color=embed_colour
                )
        
        embed.set_thumbnail(url=avatar_url)

        # Adding results
        if coin_results:
            embed.add_field(
                name='Coin 🪙',
                value=(
                    f"* **{coin_results['TotalClaims']:,}** claims\n"
                    f"* Avg claim: **{coin_results['AverageClaim']:,}** coins \n"
                    f"* Best claim: **{coin_results['BestClaim']:,}** coins\n"
                ),
                inline=True
            )
        
        if challenge_results:
            lines = [
                f"* **{challenge_results['TotalChallenges']}** challenges",
                f"* Challenged: **{challenge_results['TotalChallenger']}** users",
                f"* Challenged by: **{challenge_results['TotalChallenged']}** users",
                f"* Favourite hand: **{challenge_results['FavouriteHand'] if challenge_results['FavouriteHand'] else "Unpredictable"}**"
            ]

            if challenge_results.get('WinRate'):
                lines.append(f"* Win rate: **{challenge_results['WinRate']}**%")

            embed.add_field(
                name='Challenge ⚔️',
                value="\n".join(lines),
                inline=True
            )

        if roulette_results:
            lines = [
                f"* **{roulette_results['WagerCount']}** wagers",
            ]

            if roulette_results.get('BiggestWin'):
                lines.append(f"* Best win: **{roulette_results['BiggestWin']:,}** coins")

            if roulette_results.get('BiggestLoss'):
                lines.append(f"* Worst loss: **{roulette_results['BiggestLoss']:,}** coins")

            if roulette_results.get('WinRate'):
                lines.append(f"* Win rate: **{roulette_results['WinRate']}%**")

            embed.add_field(
                name='Roulette 🎰',
                value="\n".join(lines),
                inline=True
            )
        
        await ctx.respond(embed=embed)

def setup(bot):
    bot.add_cog(UserCog(bot))