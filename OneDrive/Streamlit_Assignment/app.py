import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Cricket Match Analyzer", layout="wide")

st.title("🏏 Cricket Match Performance Analyzer")

st.markdown("Analyze player and team performance in a cricket match.")

st.header("Team Information")

team_name = st.text_input("Enter Team Name")

overs = st.number_input("Enter Total Overs Played", min_value=1, max_value=50, value=20)

st.header("Player Performance Entry")

num_players = st.slider("Select Number of Players", 1, 11, 5)

players_data = []

for i in range(num_players):
    st.subheader(f"Player {i+1}")
    col1, col2, col3 = st.columns(3)

    with col1:
        name = st.text_input(f"Player {i+1} Name", key=f"name{i}")
    with col2:
        runs = st.number_input(f"Runs Scored", min_value=0, key=f"runs{i}")
    with col3:
        balls = st.number_input(f"Balls Faced", min_value=1, key=f"balls{i}")

    strike_rate = (runs / balls) * 100 if balls > 0 else 0

    players_data.append([name, runs, balls, strike_rate])

if st.button("Analyze Match"):

    df = pd.DataFrame(players_data, columns=["Player", "Runs", "Balls", "Strike Rate"])

    total_runs = df["Runs"].sum()
    run_rate = total_runs / overs
    highest_scorer = df.loc[df["Runs"].idxmax()]["Player"]

    st.success("Match Analysis Complete ")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Runs", total_runs)
    col2.metric("Run Rate", round(run_rate, 2))
    col3.metric("Highest Scorer", highest_scorer)

    st.subheader("Scorecard")
    st.dataframe(df)

    st.subheader("Runs Distribution")

    st.bar_chart(df.set_index("Player")["Runs"])

    st.subheader("Strike Rate Comparison")

    st.line_chart(df.set_index("Player")["Strike Rate"])

    st.subheader("Performance Summary")
    if run_rate > 8:
        st.success("Excellent Batting Performance ")
    elif run_rate > 6:
        st.info("Good Performance ")
    else:
        st.warning("Need Improvement ")