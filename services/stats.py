import pandas as pd
from utils.enums import *
from services.data import *

def get_user_balance(user_id):
    """Get user balance and streak data."""

    account = get_accounts(user_id)

    if account is None or account is False or account.empty:
        return False

    account_results = {
        "Balance": account["Balance"].iloc[0],
        "Streak": account["Streak"].iloc[0]
    }

    # Calculating streak danger
    today = pd.Timestamp.now(tz="UTC").normalize()
    last_claim = account["LastClaimDate"].iloc[0]

    days_since_claim = (today - last_claim).days

    if account_results["Streak"] < 30:
         account_results["StreakDanger"] = 0
    elif days_since_claim == 0:
        account_results["StreakDanger"] = 1
    elif days_since_claim in [1, 2]:
        account_results["StreakDanger"] = 2
    else:
        account_results["StreakDanger"] = 3

    return account_results

def get_coin_results(user_id):
    """Get user statistics based on coin activity."""
    
    transactions = get_transactions(user_id)
    if transactions is None or transactions is False or transactions.empty:
        return False
    
    # Getting coin results
    coin_results = {} 
    
    coin_results['TotalClaims'] = (
        (transactions['TransactionType'] == 1)
        ).sum()
    
    coin_results['AverageClaim'] = round(transactions.loc[
        transactions['TransactionType'] == 1, 'Amount'
        ].mean())
    
    coin_results['BestClaim'] = transactions.loc[
        transactions['TransactionType'] == 1, 'Amount'
        ].max()
    
    return coin_results

def get_challenge_results(user_id):
    """Get user statistics based on challenges activity."""
    
    # Import data and converting to pd
    challenges = get_challenges(user_id)
    if challenges is None or challenges is False or challenges.empty:
            return False
    
    challenge_results = {}
    
    # Calculate challenge statistics
    challenge_results['TotalChallenges'] = challenges['State'].isin([1, 2, 3]).sum()

    challenge_results['TotalChallenger'] = (
        (challenges['ChallengerDiscordId'] == user_id) &
        (challenges['ChallengedDiscordId'] != '0')
    ).sum()

    challenge_results['TotalChallenged'] = (
        challenges['ChallengedDiscordId'] == user_id
    ).sum()

    # Win/Loss Ratio
    challenge_wins = (
        ((challenges['State'] == 1) &
        (challenges['ChallengerDiscordId'] == user_id)).sum()
        +
        ((challenges['State'] == 2) &
        (challenges['ChallengedDiscordId'] == user_id)).sum()
    )

    challenge_results['WinRatio'] = round((challenge_wins / challenge_results['TotalChallenges']) * 100, 1) if challenge_wins > 0 else False

                
    # Filter hands where user is involved and challenge is completed
    challenger_hands = challenges.loc[
        (challenges['State'].isin([1, 2, 3])) &
        (challenges['ChallengerDiscordId'] == user_id),
        'ChallengerHand'
    ]

    challenged_hands = challenges.loc[
        (challenges['State'].isin([1, 2, 3])) &
        (challenges['ChallengedDiscordId'] == user_id),
        'ChallengedHand'
    ]

    # Combine and count
    all_hands = pd.concat([challenger_hands, challenged_hands]).value_counts()

    max_count = all_hands.max()
    tied_hands = all_hands[all_hands == max_count].index.tolist()

    # Check for draws
    if len(tied_hands) != 1:
        challenge_results['FavouriteHand'] = None
    
    # Winning hand
    else:
        best_hand_id = tied_hands[0]
        challenge_results['FavouriteHand'] = CHALLENGE_HANDS[best_hand_id]
            
    return challenge_results

def get_roulette_results(user_id):
    """Returns user statistics based on roulette activity."""
    
    transactions = get_roulettes(user_id)
    if transactions is None or transactions is False or transactions.empty:
        return False

    roulette_results = {}

    roulette_results['WagerCount'] = (
        (transactions['TransactionType'] == 4) &
        (transactions['SenderDiscordId'] == user_id)
        ).sum()
    
    biggest_win = transactions.loc[
        (transactions['TransactionType'] == 4) &
        (transactions['SenderDiscordId'] == '0'),
        'Amount'
    ].max()

    biggest_loss = transactions.loc[
        (transactions['TransactionType'] == 4) &
        (transactions['SenderDiscordId'] == user_id) &
        (transactions['Reward'].isna()),
        'Amount'
    ].max()

    roulette_results['BiggestWin'] = biggest_win if pd.notna(biggest_win) else False
    roulette_results['BiggestLoss'] = biggest_loss if pd.notna(biggest_loss) else False

    # Win/Loss Ratio
    roulette_wins = (
        ((transactions['TransactionType'] == 4) &
        (transactions['SenderDiscordId'] == '0')).sum()
    )

    roulette_results['WinRate'] = round((roulette_wins / roulette_results['WagerCount']) * 100, 1) if roulette_wins > 0 else False
        
    return roulette_results