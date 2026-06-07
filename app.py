import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Life Expectancy Data Storytelling App")

# Load Dataset
df = pd.read_csv("gapminderDataFiveYear.csv")

# Dataset Introduction
st.header("Dataset Introduction")

st.write("""
This dataset contains information about life expectancy,
population, and GDP per capita for different countries from 1952 to 2007.
The objective is to understand how India's development changed over time.
""")

# Filter India
india = df[df["country"] == "India"]

# EDA
st.header("Exploratory Data Analysis (EDA)")

st.write("Rows:", india.shape[0])
st.write("Columns:", india.shape[1])

st.dataframe(india.head())

# Visualization 1
st.header("Life Expectancy Trend")

fig1 = px.line(
    india,
    x="year",
    y="lifeExp",
    title="India Life Expectancy Over Years"
)

st.plotly_chart(fig1)

# Visualization 2
st.header("Population Growth")

fig2 = px.line(
    india,
    x="year",
    y="pop",
    title="India Population Growth"
)

st.plotly_chart(fig2)

# Visualization 3
st.header("GDP Per Capita Trend")

fig3 = px.line(
    india,
    x="year",
    y="gdpPercap",
    title="India GDP Per Capita Over Years"
)

st.plotly_chart(fig3)

# Visualization 4
st.header("GDP vs Life Expectancy")

fig4 = px.scatter(
    india,
    x="gdpPercap",
    y="lifeExp",
    title="GDP Per Capita vs Life Expectancy"
)

st.plotly_chart(fig4)

# Insights
st.header("Insights and Findings")

st.write("""
1. Life expectancy in India increased steadily over the years.
2. Population showed continuous growth.
3. GDP per capita increased significantly.
4. Higher GDP per capita is associated with higher life expectancy.
""")

# Conclusion
st.header("Conclusion and Recommendations")

st.write("""
India has shown significant improvements in health and economic conditions.
The increase in GDP per capita and life expectancy suggests overall development.
Continued investment in healthcare, education, and economic growth can further improve quality of life.
""")