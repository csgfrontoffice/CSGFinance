import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Read in data
df = pd.read_csv("csgbudget.csv")

# Title
st.title("CSG Budget History Data")
st.markdown("Where does your student fee go? An overview of CSG's budget from 2019 to 2025")

# Select a semester from a dropdown select to view a pie chart
semesters = df["Semester"].unique()
selected_semester = st.selectbox("Choose a semester to view", semesters)
selected_data = df[(df["Semester"] == selected_semester) &
    (~df["Budget Category"].isin(["Fee Collected", "TOTAL", "Rollover from Past Semester"]))]
fig = px.pie(
    selected_data,
    values = "Amount",
    names = "Budget Category",
    title=f"Budget Breakdown - {selected_semester}"
)
st.plotly_chart(fig)

# See total spending by year (by administration from April of one year to end of March of the next), as well as how individual categories change from year to year
st.write(" ")
st.write(" ")
st.text("The CSG Administrative year runs from April of one year until late March of the next. Many of the following data visualizations will depict data using Administrative Years, rather than semesters or years.")
df_copy = df.copy()

# Map semesters to an administration
mapped_admin_from_sem = {
#2019-2020
    "Sp/Su 2019": "2019-2020",
    "F2019":      "2019-2020",
    "W2020":      "2019-2020",
#2020-2021
    "Sp/Su 2020": "2020-2021",
    "F2020":      "2020-2021",
    "W2021":      "2020-2021",
#2021-2022
    "Sp/Su 2021": "2021-2022",
    "F2021":      "2021-2022",
    "W2022":      "2021-2022",
#2022-2023
    "Sp/Su 2022": "2022-2023",
    "F2022":      "2022-2023",
    "W2023":      "2022-2023",
#2023-2024
    "Sp/Su 2023": "2023-2024",
    "F2023":      "2023-2024",
    "W2024":      "2023-2024",
#2024-2025
    "Sp/Su 2024": "2024-2025",
    "F2024":      "2024-2025",
    "W2025":      "2024-2025",
#2025-2026
    "Sp/Su 2025": "2025-2026",
    "F2025":      "2025-2026",
    "W2026":      "2025-2026",
}

df_copy["Administration"] = df_copy["Semester"].map(mapped_admin_from_sem)
df_filtered = df_copy[~df_copy["Budget Category"].isin(["Fee Collected", "TOTAL", "Unallocated", "Rollover from Past Semester"])]
df_grouped = df_filtered.groupby(["Administration", "Budget Category"])["Amount"]
df_totals = df_grouped.sum().reset_index()

fig_line = px.line(
    df_totals,
    x="Administration",
    y="Amount",
    color="Budget Category",
    title="CSG Spending for Budget Categories by Administrative Year",
    subtitle= "Click on a category once to hide it from the chart. Click twice to isolate that line.",
    markers=True,
    color_discrete_sequence= px.colors.qualitative.Light24
)

st.plotly_chart(fig_line)
st.text("The total CSG budget varies due to changes in the number/cost of student fees, rollover, as well as other factors. The graph below depicts the changes in overall budget over the past six administrations.")

just_total = df_copy[df_copy["Budget Category"] == "TOTAL"]
df_grouped2 = just_total.groupby("Administration")["Amount"].sum().reset_index()
fig_line2 = px.line(
    df_grouped2,
    x="Administration",
    y="Amount",
    title="Total CSG Budget Amount by Administration",
    markers=True
)

st.plotly_chart(fig_line2)

# Stacked bar charts to show proportions of category spending per semester

st.text("Since both total spending and individual category allocations vary year to year, the following stacked bar charts show how funds were proportionally distributed across categories. This allows you to compare spending patterns across semesters or administrative years, and see how each category contributed to the overall budget.")

bar_data = df[~df["Budget Category"].isin(["Fee Collected", "TOTAL", "Rollover from Past Semester"])]


fig_stackedbarchart = px.bar(
    bar_data, 
    x="Semester", 
    y="Amount", 
    color="Budget Category", 
    title="CSG Spending per Semester Proportional to Total",
    barmode="stack",
    color_discrete_sequence=px.colors.qualitative.Plotly
)



st.plotly_chart(fig_stackedbarchart)


fig_stackedbarchart2 = px.bar(
    df_totals,
    x="Administration",
    y="Amount",
    color="Budget Category",
    title="CSG Spending per Administration",
    barmode="stack",
    color_discrete_sequence=px.colors.qualitative.Plotly
)

st.plotly_chart(fig_stackedbarchart2)


