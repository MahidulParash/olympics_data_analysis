import streamlit as st
import pandas as pd
import plotly.express as px

import helper
import preprocessor

df = preprocessor.preprocess()
title = ''
st.sidebar.title('Olympics Analysis')
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medals', 'Summary', 'Countries', 'Athletes')
)

if user_menu == 'Overall':
    st.dataframe(df)

if user_menu == 'Medals':
    st.sidebar.header('Medal Tally')
    countries, years = helper.country_medal_list(df)
    selected_country = st.sidebar.selectbox('Select Country', countries)
    selected_year = st.sidebar.selectbox('Select Year', years)
    if selected_year == 'Overall' and selected_country == 'Overall':
        title = 'Overall Medal Tally'
    if selected_year == 'Overall' and selected_country != 'Overall':
        title = 'Overall Medal Tally for ' + selected_country
    if selected_year != 'Overall' and selected_country == 'Overall':
        title = 'Overall Medal Tally in ' + str(selected_year)
    if selected_year != 'Overall' and selected_country != 'Overall':
        title = 'Medal Tally for ' + selected_country + ' in ' + str(selected_year)
    st.header(title)
    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    st.dataframe(medal_tally)
if user_menu == 'Summary':
    st.header('Summary')
    editions = df['Year'].unique().shape[0] - 1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    nation = df['region'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    u_athletes = df.drop_duplicates(subset='Name')
    m_athletes = u_athletes[u_athletes['Sex'] == 'M'].shape[0]
    f_athletes = u_athletes[u_athletes['Sex'] == 'F'].shape[0]

    # First row of stats
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Editions", editions)
    col2.metric("Cities", cities)
    col3.metric("Sports", sports)
    col4.metric("Events", events)

    # Second row of stats
    col5, col6, col7, col8 = st.columns(4)
    col5.metric("Nations", nation)
    col6.metric("Athletes", athletes)
    col7.metric("Male", m_athletes)
    col8.metric("Female", f_athletes)

    df_yr_nation = helper.over_time(df,'region')
    df_yr_events = helper.over_time(df,'Event')
    df_yr_athletes = helper.over_time(df,'Name')

    st.title('Nations Over Time')
    df_yr_nation.rename(columns = {'count':'No. of Countries'}, inplace = True)
    fig = px.line(df_yr_nation, x = 'Year', y = 'No. of Countries')
    st.plotly_chart(fig)

    st.title('Events Over Time')
    df_yr_events.rename(columns={'count': 'No. of Events'}, inplace=True)
    fig = px.line(df_yr_events, x='Year', y='No. of Events')
    st.plotly_chart(fig)

    st.title('Athletes Over Time')
    df_yr_athletes.rename(columns={'count': 'No. of Athletes'}, inplace=True)
    fig = px.line(df_yr_athletes, x='Year', y='No. of Athletes')
    st.plotly_chart(fig)