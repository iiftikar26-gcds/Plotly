#Name: Irhan Iftikar
#Date: February 2026
#Description: Using Plotly to graph S&P500 Data

#Imports Plotly and Pandas
import pandas as pd
import plotly.express as px

#Uploads stock data into a dataframe and graphs it
df = pd.read_csv("stocks.csv")
fig = px.line(
    df,
    x="Date",
    y="SP500",
    title="S&P500 Over Time - Irhan"
)
fig.show()