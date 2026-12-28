import pandas as pd
from services.data import *

def get_in_danger():
    accounts = get_accounts()

    # Drop Hizza account
    accounts = accounts.drop(accounts[accounts['DiscordId'] == "0"].index) 

    accounts = accounts.sort_values(by='Streak', ascending=False)
    
    today = pd.Timestamp.now(tz="UTC").normalize()
    accounts['days_since_claim'] = (today - accounts['LastClaimDate']).dt.days
    
    data = {
        'users' : [],
        'streak_num' : []
    }
    
    for i, row in accounts.iterrows():
        if row['days_since_claim'] in [1, 2] and row['Streak'] > 30:
            data['users'].append(row['DiscordId'])
            data['streak_num'].append(str(row['Streak']))
            
    return data