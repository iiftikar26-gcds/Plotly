#Name: Irhan Iftikar
#Date: February 2026
#Description: Using Plotly to graph world data in 2007

#Imports Plotly and saves pre-loaded data into a dataframe
import plotly.express as px
df = px.data.gapminder()

#Creates figure to graph and shows the graph
fig = px.scatter(
    df[df.year==2007],
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="continent",
    hover_name="country",
    log_x=True,
    title="World Development in 2007 - Irhan"
)
fig.show()