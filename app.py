import pandas as pd
import streamlit as st

from erlang import agents_needed, avg_wait, within

st.title("Queue Optimiser")
st.write("How many agents did a bank call centre need in each hour, and how many did it have?")

# one row per weekday and hour, made by the notebook
plan = pd.read_csv("data/staffing_plan.csv")

# choices in the sidebar
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
day = st.sidebar.selectbox("Day", days)
target = st.sidebar.slider("Callers answered in time (%)", 50, 95, 80)
seconds = st.sidebar.slider("Answered within (seconds)", 10, 120, 20)
busy = st.sidebar.checkbox("Plan for a busy day")

# agents needed in each hour of the chosen day
today = plan[plan["weekday"] == day].set_index("hour")
if busy:
    today["lam"] = today["lam_busy"]
today["needed"] = [agents_needed(l, m, target / 100, seconds) for l, m in zip(today["lam"], today["mu"])]

st.subheader(f"{day}: agents needed and agents the bank had")
chart = today[["c_time", "needed"]].rename(columns={"c_time": "bank had"})
st.line_chart(chart, x_label="hour of day", y_label="agents")

# try a different number of agents in one hour
st.subheader("Try it yourself")
hour = st.selectbox("Hour", today.index, index=int(today["lam"].argmax()))
row = today.loc[hour]
c = st.slider("Agents taking calls", 1, 25, int(row["needed"]))

wait = avg_wait(row["lam"], row["mu"], c)
col1, col2, col3 = st.columns(3)
col1.metric("Calls per hour", round(row["lam"]))
col2.metric("Average wait", "keeps growing" if wait == float("inf") else f"{wait:.0f} s")
col3.metric(f"Answered within {seconds} s", f"{within(row['lam'], row['mu'], c, seconds):.0%}")

if c >= row["needed"]:
    st.success(f"{c} agents is enough to meet the target.")
else:
    st.warning(f"{c} agents is not enough. The target needs {int(row['needed'])}.")

st.caption("Erlang C assumes nobody hangs up, so the number needed is slightly high. "
           "Data: Anonymous Bank call centre, 1999, Technion SEELab.")