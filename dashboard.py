
"""Mission Telemetry Analytics Dashboard - S15"""

import matplotlib.pyplot as plt
import streamlit as st

from modules.analytics import (
    load_telemetry,
    get_overview,
    get_robot_summary,
    get_battery_history,
    get_zone_summary
)

from modules.alerts import check_alerts


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="S15 | Robot Telemetry",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    .main-title {
        font-size: 32px;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 0;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 14px;
        margin-bottom: 25px;
    }

    [data-testid="stMetric"] {
        background-color: #172235;
        border: 1px solid #263449;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #94a3b8;
    }

    [data-testid="stMetricValue"] {
        color: #38bdf8;
    }

    h2, h3 {
        color: #e2e8f0;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #263449;
        border-radius: 10px;
    }

    .status-text {
        color: #38bdf8;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<p class="main-title">🤖 Mission Telemetry Dashboard</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">S15 | Autonomous Warehouse Robot Fleet Monitoring</p>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:
    df = load_telemetry()
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()

if df.empty:
    st.warning("No telemetry data available.")
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("⚙️ Dashboard Controls")

st.sidebar.markdown("### Robot Selection")

robot_options = sorted(df["robot_id"].unique().tolist())

selected = st.sidebar.multiselect(
    "Select robots",
    robot_options,
    default=robot_options
)

if not selected:
    st.warning("Please select at least one robot.")
    st.stop()

filtered = df[df["robot_id"].isin(selected)]

st.sidebar.divider()

st.sidebar.markdown("### Dataset Information")

st.sidebar.metric("Total Readings", len(df))
st.sidebar.metric("Selected Readings", len(filtered))
st.sidebar.metric("Active Robots", len(selected))


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

overview = get_overview(filtered)

st.subheader("📊 Fleet Overview")

cols = st.columns(6)

metrics = [
    ("Robots", overview["total_robots"]),
    ("Readings", len(filtered)),
    ("Avg Battery", f'{overview["average_battery"]}%'),
    ("Avg Speed", f'{overview["average_speed"]} m/s'),
    ("Distance", f'{overview["total_distance"]} m'),
    ("Tasks", overview["total_tasks"])
]

for col, (label, value) in zip(cols, metrics):
    col.metric(label, value)


st.divider()


# --------------------------------------------------
# PERFORMANCE AND ANALYTICS
# --------------------------------------------------

summary = get_robot_summary(filtered)

performance_tab, battery_tab, zone_tab, alerts_tab, raw_tab = st.tabs([
    "📈 Performance",
    "🔋 Battery",
    "📍 Zones",
    "🚨 Alerts",
    "📋 Raw Data"
])


# --------------------------------------------------
# PERFORMANCE TAB
# --------------------------------------------------

with performance_tab:

    st.subheader("Robot Performance Analysis")

    left, right = st.columns(2)

    with left:

        st.markdown("#### Average Battery by Robot")

        fig, ax = plt.subplots(figsize=(7, 4))

        bars = ax.bar(
            summary["robot_id"],
            summary["average_battery"],
            color="#38bdf8"
        )

        ax.bar_label(bars, fmt="%.1f%%")
        ax.set_ylim(0, 110)
        ax.set_ylabel("Battery (%)")
        ax.set_facecolor("#172235")
        fig.patch.set_facecolor("#172235")
        ax.tick_params(colors="white")
        ax.yaxis.label.set_color("white")
        ax.set_title("Battery Performance", color="white")

        for spine in ax.spines.values():
            spine.set_visible(False)

        st.pyplot(fig)
        plt.close(fig)

    with right:

        st.markdown("#### Maximum Temperature by Robot")

        fig, ax = plt.subplots(figsize=(7, 4))

        bars = ax.bar(
            summary["robot_id"],
            summary["maximum_temperature"],
            color="#f59e0b"
        )

        ax.bar_label(bars, fmt="%.1f°C")
        ax.set_ylabel("Temperature (°C)")
        ax.set_facecolor("#172235")
        fig.patch.set_facecolor("#172235")
        ax.tick_params(colors="white")
        ax.yaxis.label.set_color("white")
        ax.set_title("Temperature Monitoring", color="white")

        for spine in ax.spines.values():
            spine.set_visible(False)

        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    st.markdown("#### Tasks Completed by Robot")

    task_summary = filtered.groupby("robot_id")[
        "tasks_completed"
    ].sum()

    fig, ax = plt.subplots(figsize=(10, 4))

    bars = ax.bar(
        task_summary.index,
        task_summary.values,
        color="#818cf8"
    )

    ax.bar_label(bars)
    ax.set_ylabel("Tasks Completed")
    ax.set_facecolor("#172235")
    fig.patch.set_facecolor("#172235")
    ax.tick_params(colors="white")
    ax.yaxis.label.set_color("white")
    ax.set_title("Robot Productivity", color="white")

    for spine in ax.spines.values():
        spine.set_visible(False)

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("#### Robot Performance Summary")
    st.dataframe(summary, use_container_width=True, hide_index=True)


# --------------------------------------------------
# BATTERY TAB
# --------------------------------------------------

with battery_tab:

    st.subheader("🔋 Battery Monitoring")

    robot = st.selectbox(
        "Choose a robot",
        sorted(filtered["robot_id"].unique())
    )

    history = get_battery_history(filtered, robot)

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(
        history["timestamp"],
        history["battery"],
        color="#38bdf8",
        marker="o",
        linewidth=2
    )

    ax.set_title(f"Battery History - {robot}", color="white")
    ax.set_ylabel("Battery (%)")
    ax.set_ylim(0, 105)
    ax.tick_params(axis="x", rotation=30, colors="white")
    ax.tick_params(axis="y", colors="white")
    ax.set_facecolor("#172235")
    fig.patch.set_facecolor("#172235")

    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    st.markdown("#### Battery History Records")
    st.dataframe(history, use_container_width=True, hide_index=True)


# --------------------------------------------------
# ZONE TAB
# --------------------------------------------------

with zone_tab:

    st.subheader("📍 Warehouse Zone Analytics")

    zone_summary = get_zone_summary(filtered)

    st.dataframe(
        zone_summary,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# ALERTS TAB
# --------------------------------------------------

with alerts_tab:

    st.subheader("🚨 System Alerts")

    alerts = check_alerts(filtered)

    if not alerts:
        st.success("All systems operating normally.")

    else:

        for alert in alerts:

            if alert.startswith("CRITICAL"):
                st.error(alert)

            elif alert.startswith("WARNING"):
                st.warning(alert)

            else:
                st.success(alert)


# --------------------------------------------------
# RAW DATA TAB
# --------------------------------------------------

with raw_tab:

    st.subheader("📋 Raw Telemetry Data")

    st.caption(
        f"Displaying {len(filtered)} readings from "
        f"{len(selected)} selected robots."
    )

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="⬇️ Download Telemetry CSV",
        data=filtered.to_csv(index=False),
        file_name="robot_telemetry.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "S15 | Mission Telemetry Analytics Dashboard | "
    "Robot Fleet Monitoring System"
)
