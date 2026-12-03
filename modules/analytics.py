"""Pandas analysis functions for the dashboard."""
from pathlib import Path
import pandas as pd
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "robot_telemetry.csv"

def load_telemetry(file_path: Path = DATA_FILE) -> pd.DataFrame:
    if not Path(file_path).exists():
        raise FileNotFoundError(f"CSV not found: {file_path}. Run py -m modules.data_generator")
    return pd.read_csv(file_path, parse_dates=["timestamp"])

def get_overview(df: pd.DataFrame) -> dict:
    active_speeds = df.loc[df["status"] == "Active", "speed"]
    return {
        "total_robots": int(df["robot_id"].nunique()),
        "average_battery": round(float(df["battery"].mean()), 1),
        "average_speed": round(float(active_speeds.mean()), 2) if not active_speeds.empty else 0,
        "total_distance": round(float(df.groupby("robot_id")["distance"].max().sum()), 2),
        "total_tasks": int(df["tasks_completed"].sum())
    }

def get_robot_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("robot_id").agg(
        average_speed=("speed", "mean"), average_battery=("battery", "mean"),
        maximum_temperature=("temperature", "max"), total_tasks=("tasks_completed", "sum"),
        obstacles=("obstacles_detected", "sum"), latest_status=("status", "last"),
        zone=("zone", "last")
    ).reset_index().round(2).sort_values("total_tasks", ascending=False)

def get_battery_history(df: pd.DataFrame, robot_id: str) -> pd.DataFrame:
    return df[df["robot_id"] == robot_id][["timestamp", "battery"]].sort_values("timestamp")

def get_zone_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("zone").agg(
        robots=("robot_id", "nunique"), tasks=("tasks_completed", "sum"),
        obstacles=("obstacles_detected", "sum")
    ).reset_index()

def get_robot_ranking(df: pd.DataFrame) -> pd.DataFrame:
    ranking = df.groupby("robot_id").agg(
        total_tasks=("tasks_completed", "sum"),
        total_distance=("distance", "max"),
        average_battery=("battery", "mean")
    ).reset_index()
    ranking = ranking.sort_values(by="total_tasks", ascending=False)
    ranking.insert(0, "rank", range(1, len(ranking) + 1))
    return ranking.round(2)
