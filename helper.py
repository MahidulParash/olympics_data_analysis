def medal_tally(df):
    medal_tally = df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Sport', 'Medal', 'Event'])
    medal_tally = medal_tally.groupby('region').sum()[['Gold', 'Silver', 'Bronze']].assign(
        Total=lambda x: x['Gold'] + x['Silver'] + x['Bronze']).sort_values(['Gold', 'Silver', 'Bronze'], ascending=False).reset_index()
    return medal_tally

def country_medal_list(df):
    years = df['Year'].unique().tolist()
    years.sort(reverse=True)
    years.insert(0, 'Overall')
    countries = df['region'].dropna().unique().tolist()
    countries.sort()
    countries.insert(0, 'Overall')

    return countries, years

def fetch_medal_tally(df, year, country):
    flag = 0
    medal_df = df.drop_duplicates(subset = ['Team', 'NOC', 'Games', 'Sport', 'Medal', 'Event'])
    if year == 'Overall' and country == 'Overall':
        filter_df = medal_df
    if year == 'Overall' and country != 'Overall':
        flag = 1
        filter_df = medal_df[medal_df['region'] == country]
    if year != 'Overall' and country == 'Overall':
        filter_df = medal_df[medal_df['Year'] == int(year)]
    if year != 'Overall' and country != 'Overall':
        filter_df = medal_df[(medal_df['region'] == country) & (medal_df['Year'] == int(year))]
    if flag == 1:
        x = filter_df.groupby('Year').sum()[['Gold', 'Silver', 'Bronze']].assign(Total=lambda x: x['Gold'] + x['Silver'] + x['Bronze']).sort_values(['Year'], ascending = False).reset_index()
    else:
        x = filter_df.groupby('region').sum()[['Gold', 'Silver', 'Bronze']].assign(Total=lambda x: x['Gold'] + x['Silver'] + x['Bronze']).sort_values(['Gold', 'Silver', 'Bronze'], ascending = False).reset_index()
    return x

def over_time(df, parameter):
    df_yr = df.drop_duplicates(['Year', parameter])
    ovr_time = df_yr['Year'].value_counts().reset_index().sort_values('Year', ascending=False)
    return ovr_time