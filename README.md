# HizzaStats
HizzaStats is a [Hizza](https://github.com/Android2771/hizza) economy  companion Discord bot for user and community statistics.

## Features
### `/stats`
Displays given user's statistics based on Hizza activity (coin claim, challenges, and roulette).

<p align="center">
<img src="screenshots/stats_compact.png" alt="Compact Stats" width="400">
</p>

### `/balancehistory user`
Displays a line plot of the given user's balance history depending on `mode`. Current modes:
- `l100transactions` (default): Balance after every transactions for the past 100 transactions (plus current balance).
- `l30days`: Balance at the end of day for the last 30 days (including today).


<p align="center">
<img src="screenshots/balancehistory_l30days.png" alt="BalanceHistory User Last30Days" width="370">
</p>

### `/balancehistory top5`
Displays a line plot of the user balance history at the end of the day for the last 30 days for the current top 5 users on the coin leaderboard.

### `/economy`
Displays a pie chart of the current biggest shares of the Hizza economy.

<p align="center">
<img src="screenshots/economy_pie.png" alt="Economy Pie" width="320">
</p>

### `/insanedestiny`
Returns the date for the next insane destiny day.

### `/tomorrow`
Shows tomorrow's destiny.

### `/leaderboard danger`

Shows all users in danger of losing their coin streak.