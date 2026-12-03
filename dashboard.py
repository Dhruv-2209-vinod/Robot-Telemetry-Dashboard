"""Streamlit dashboard for the S15 robot telemetry project."""
import matplotlib.pyplot as plt
import streamlit as st
from modules.analytics import load_telemetry, get_overview, get_robot_summary, get_battery_history, get_zone_summary
from modules.alerts import check_alerts

st.set_page_config(page_title="Robot Telemetry Dashboard", page_icon="🤖", layout="wide")
st.title("🤖 Mission Telemetry Analytics Dashboard")
st.caption("Simulated warehouse robot fleet monitoring")
try:
    df = load_telemetry()
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()

robot_options = sorted(df["robot_id"].unique().tolist())
selected = st.multiselect("Choose robots", robot_options, default=robot_options)
filtered = df[df["robot_id"].isin(selected)]
if filtered.empty:
    st.warning("Select at least one robot.")
    st.stop()

overview = get_overview(filtered)
cols = st.columns(5)
labels = [("Robots", overview["total_robots"]), ("Average battery", f'{overview["average_battery"]}%'),
          ("Average speed", f'{overview["average_speed"]} m/s'), ("Total distance", f'{overview["total_distance"]} m'),
          ("Tasks completed", overview["total_tasks"])]
for col, (label, value) in zip(cols, labels):
    col.metric(label, value)

summary = get_robot_summary(filtered)
st.subheader("Robot performance")
left, right = st.columns(2)
with left:
    fig, ax = plt.subplots()
    bars = ax.bar(summary["robot_id"], summary["average_battery"])
    ax.bar_label(bars, fmt="%.1f%%")
    ax.set_title("Average battery by robot")
    ax.set_ylabel("Battery (%)")
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    plt.close(fig)
with right:
    fig, ax = plt.subplots()
    bars = ax.bar(summary["robot_id"], summary["maximum_temperature"])
    ax.bar_label(bars, fmt="%.1f°C")
    ax.set_title("Maximum temperature by robot")
    ax.set_ylabel("Temperature (°C)")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Tasks completed by robot")
task_summary = filtered.groupby("robot_id")["tasks_completed"].sum()

fig, ax = plt.subplots()
ax.bar(task_summary.index, task_summary.values, color="steelblue")
ax.set_title("Tasks Completed by Robot")
ax.set_xlabel("Robot ID")
ax.set_ylabel("Tasks Completed")
st.pyplot(fig)
plt.close(fig)
st.subheader("Battery history")
robot = st.selectbox("Select robot", sorted(filtered["robot_id"].unique()))
history = get_battery_history(filtered, robot)
fig, ax = plt.subplots()
ax.plot(history["timestamp"], history["battery"], marker="o")
ax.set_title(f"Battery readings – {robot}")
ax.set_ylabel("Battery (%)")
ax.tick_params(axis="x", rotation=30)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("Robot summary")
st.dataframe(summary, width="stretch")
st.subheader("Warehouse zone summary")
st.dataframe(get_zone_summary(filtered), width="stretch")
st.subheader("System alerts")
for alert in check_alerts(filtered):
    if alert.startswith("CRITICAL"):
        st.error(alert)
    elif alert.startswith("WARNING"):
        st.warning(alert)
    else:
        st.success(alert)
with st.expander("View raw telemetry data"):
    st.dataframe(filtered, width="stretch")
st.download_button(
    label="Download Telemetry CSV",
    data=filtered.to_csv(index=False),
    file_name="robot_telemetry.csv",
    mime="text/csv"
)