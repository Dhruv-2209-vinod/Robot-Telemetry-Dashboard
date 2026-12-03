"""Generate simulated readings for five warehouse robots."""
from pathlib import Path
import numpy as np
import pandas as pd

OUTPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "robot_telemetry.csv"

def generate_telemetry(readings_per_robot: int = 30, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    robot_ids = ["R001", "R002", "R003", "R004", "R005"]
    zones = ["A1", "A2", "B1", "B2"]
    for number, robot_id in enumerate(robot_ids):
        battery = float(rng.integers(75, 101))
        total_distance = 0.0
        for reading in range(readings_per_robot):
            status = str(rng.choice(["Active", "Active", "Active", "Idle", "Charging", "Stopped"]))
            speed = round(float(rng.uniform(2, 6)), 2) if status == "Active" else 0.0
            if status == "Charging":
                battery = min(100, battery + float(rng.uniform(1, 3)))
            else:
                battery = max(5, battery - float(rng.uniform(0.2, 1.8)))
            temperature = round(float(rng.normal(38 + number, 7)), 1)
            if reading % 13 == 0 and number == 2:
                temperature = 59.0
            total_distance += speed * float(rng.uniform(0.5, 1.5))
            rows.append({
                "timestamp": pd.Timestamp("2026-01-01 09:00") + pd.Timedelta(minutes=reading * 5),
                "robot_id": robot_id, "speed": speed, "battery": round(battery, 1),
                "temperature": temperature, "distance": round(total_distance, 2),
                "tasks_completed": int(rng.integers(0, 3)) if status == "Active" else 0,
                "obstacles_detected": int(rng.poisson(0.25)),
                "status": status, "zone": str(rng.choice(zones))
            })
    return pd.DataFrame(rows)

def save_telemetry(df: pd.DataFrame, output_file: Path = OUTPUT_FILE) -> Path:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)
    return output_file

if __name__ == "__main__":
    data = generate_telemetry(readings_per_robot=40)
    path = save_telemetry(data)
    print(f"Generated {len(data)} readings. CSV saved to: {path}")
