import pandas as pd
# read the csv files
athletes_df = pd.read_csv('athlete_events.csv')
region_df = pd.read_csv('noc_regions.csv')

def preprocess():
    global athletes_df, region_df
    # filter only summer
    athletes_df = athletes_df[athletes_df['Season'] == 'Summer']
    # merge the two dataframes based on NOC
    df = athletes_df.merge(region_df, on='NOC', how='left')
    # drop duplicates
    df.drop_duplicates(inplace=True)
    # one hot encoding medals
    medal_df = pd.get_dummies(df['Medal'], dtype=int)
    df = pd.concat([df, medal_df], axis=1)
    return df