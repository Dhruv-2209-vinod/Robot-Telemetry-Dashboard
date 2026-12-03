"""Rule-based alerts from the latest reading for each robot."""
import pandas as pd

def check_alerts(df: pd.DataFrame) -> list[str]:
    alerts = []
    if df.empty:
        return ["No telemetry data is available."]
    for robot_id, rows in df.groupby("robot_id"):
        latest = rows.sort_values("timestamp").iloc[-1]
        if latest["obstacles_detected"] >= 3:
            alerts.append(
                f"WARNING: {robot_id} detected {latest['obstacles_detected']} obstacles in its latest reading."
            )
        if latest["battery"] < 10:
            alerts.append(f"CRITICAL: {robot_id} battery is {latest['battery']}%. Charge immediately.")
        elif latest["battery"] < 25:
            alerts.append(f"WARNING: {robot_id} battery is low ({latest['battery']}%).")
        if latest["temperature"] > 55:
            alerts.append(f"CRITICAL: {robot_id} temperature is high ({latest['temperature']}°C).")
        if latest["status"] == "Stopped":
            alerts.append(f"WARNING: {robot_id} is currently stopped.")
        if latest["status"] == "Active" and latest["speed"] == 0:
            alerts.append(f"WARNING: {robot_id} is Active but has zero speed.")
    return alerts or ["No problems detected in the latest readings."]
