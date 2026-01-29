import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="International Football Data Analysis",
    page_icon="⚽",
    layout="wide"
)

sns.set_style("whitegrid")

# ===============================
# LOAD DATA
# ===============================
@st.cache_data
def load_data():
    results = pd.read_csv("data/results.csv")
    goals = pd.read_csv("data/goalscorers.csv")
    shootouts = pd.read_csv("data/shootouts.csv")

    results["date"] = pd.to_datetime(results["date"])
    results["year"] = results["date"].dt.year
    results["total_goals"] = results["home_score"] + results["away_score"]

    return results, goals, shootouts


results, goals, shootouts = load_data()

# ===============================
# SIDEBAR NAVIGATION
# ===============================
st.sidebar.title("⚽ Football Analytics")
page = st.sidebar.radio(
    "Navigation",
    [
        "📊 Overview",
        "⚽ Team Performance",
        "⏱️ Goal Analysis",
        "🎯 Penalty Shootouts",
        "ℹ️ About Project"
    ]
)

# ===============================
# OVERVIEW PAGE
# ===============================
if page == "📊 Overview":
    st.title("⚽ International Football Data Analysis")
    st.markdown("Historical performance, goals, and penalty shootout analysis")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Matches", f"{len(results):,}")
    col2.metric("Total Goals", f"{results['total_goals'].sum():,}")
    col3.metric(
        "Years Covered",
        f"{results['year'].min()} - {results['year'].max()}"
    )

    st.divider()

    st.subheader("📈 Goals Over Time")

    year_range = st.slider(
        "Select Year Range",
        int(results["year"].min()),
        int(results["year"].max()),
        (1950, 2020)
    )

    filtered = results[
        (results["year"] >= year_range[0]) &
        (results["year"] <= year_range[1])
    ]

    goals_per_year = filtered.groupby("year")["total_goals"].mean()

    fig, ax = plt.subplots()
    ax.plot(goals_per_year)
    ax.set_title("Average Goals per Match")
    ax.set_xlabel("Year")
    ax.set_ylabel("Goals")

    st.pyplot(fig)

# ===============================
# TEAM PERFORMANCE PAGE
# ===============================
elif page == "⚽ Team Performance":
    st.title("⚽ Team Performance Analysis")

    home_wins = results[
        results["home_score"] > results["away_score"]
    ]["home_team"].value_counts()

    away_wins = results[
        results["away_score"] > results["home_score"]
    ]["away_team"].value_counts()

    total_wins = (
        home_wins + away_wins
    ).fillna(0).sort_values(ascending=False).head(10)

    fig, ax = plt.subplots()
    sns.barplot(
        x=total_wins.values,
        y=total_wins.index,
        ax=ax
    )
    ax.set_title("Top 10 Teams by Total Wins")
    ax.set_xlabel("Wins")
    ax.set_ylabel("Team")

    st.pyplot(fig)

# ===============================
# GOAL ANALYSIS PAGE
# ===============================
elif page == "⏱️ Goal Analysis":
    st.title("⏱️ Goal Analysis")

    st.subheader("Goal Timing Distribution")

    fig, ax = plt.subplots()
    sns.histplot(
        goals["minute"],
        bins=30,
        kde=True,
        ax=ax
    )
    ax.set_title("Goals by Minute")
    ax.set_xlabel("Minute")
    ax.set_ylabel("Number of Goals")

    st.pyplot(fig)

    st.subheader("Top 10 Goal Scorers")

    top_scorers = goals["scorer"].value_counts().head(10)

    fig, ax = plt.subplots()
    sns.barplot(
        x=top_scorers.values,
        y=top_scorers.index,
        ax=ax
    )
    ax.set_title("Top 10 International Goal Scorers")
    ax.set_xlabel("Goals")
    ax.set_ylabel("Player")

    st.pyplot(fig)

# ===============================
# PENALTY SHOOTOUT PAGE
# ===============================
elif page == "🎯 Penalty Shootouts":
    st.title("🎯 Penalty Shootout Analysis")

    shootout_wins = shootouts["winner"].value_counts().head(10)

    fig, ax = plt.subplots()
    sns.barplot(
        x=shootout_wins.values,
        y=shootout_wins.index,
        ax=ax
    )
    ax.set_title("Top Teams in Penalty Shootouts")
    ax.set_xlabel("Shootout Wins")
    ax.set_ylabel("Team")

    st.pyplot(fig)

# ===============================
# ABOUT PAGE
# ===============================
elif page == "ℹ️ About Project":
    st.title("ℹ️ About This Project")

    st.markdown("""
    **International Football Data Analysis** is a data analytics and visualization project
    built using historical international football data (1872–2026).

    ### Tech Stack
    - Python
    - Pandas & NumPy
    - Matplotlib & Seaborn
    - Streamlit

    ### What This Project Demonstrates
    - Data cleaning & feature engineering  
    - Exploratory Data Analysis (EDA)  
    - Data visualization & storytelling  
    - Interactive dashboard development  

    This project is designed as a **portfolio-ready data analyst project**.
    """)