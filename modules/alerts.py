
"""Alert detection for warehouse robot telemetry."""

def check_alerts(df):
    """
    Checks the latest telemetry readings of each robot
    and returns warnings, critical alerts, or information.
    """
    alerts = []

    # Check whether telemetry data is available
    if df.empty:
        return ["No telemetry data is available."]

    # Process each robot separately
    for robot_id, rows in df.groupby("robot_id"):

        # Get the latest reading of the robot
        latest = rows.sort_values("timestamp").iloc[-1]

        # 1. Battery alerts
        if latest["battery"] < 10:
            alerts.append(
                f"CRITICAL: {robot_id} battery is very low."
            )

        elif latest["battery"] < 25:
            alerts.append(
                f"WARNING: {robot_id} battery is low."
            )

        # 2. Temperature alert
        if latest["temperature"] > 55:
            alerts.append(
                f"CRITICAL: {robot_id} temperature is too high."
            )

        # 3. Stopped robot alert
        if latest["status"] == "Stopped":
            alerts.append(
                f"WARNING: {robot_id} has stopped."
            )

        # 4. Abnormal movement alert
        if latest["status"] == "Active" and latest["speed"] == 0:
            alerts.append(
                f"WARNING: {robot_id} is active but has zero speed."
            )

        # 5. Obstacle detection alert
        if latest["obstacles_detected"] >= 3:
            alerts.append(
                f"WARNING: {robot_id} detected "
                f"{latest['obstacles_detected']} obstacles "
                "in its latest reading."
            )

        # 6. Fully charged robot alert
        if latest["status"] == "Charging" and latest["battery"] >= 100:
            alerts.append(
                f"INFO: {robot_id} battery is full. "
                "It may be ready to return to work."
            )

    # Return alerts or normal status
    if not alerts:
        return ["No problems detected in the latest readings."]

    return alerts
