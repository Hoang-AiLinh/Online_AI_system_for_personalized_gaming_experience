import time
import random
import pandas as pd
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Player(Base):
    __tablename__ = "player_input"

    id = Column(Integer, primary_key=True, autoincrement=True)
    PlayerID = Column(Integer)
    Age = Column(Integer)
    Gender = Column(String(20))
    Location = Column(String(50))
    GameGenre = Column(String(50))
    PlayTimeHours = Column(Float)
    InGamePurchases = Column(Integer)
    GameDifficulty = Column(String(20))
    SessionsPerWeek = Column(Integer)
    AvgSessionDurationMinutes = Column(Integer)
    PlayerLevel = Column(Integer)
    AchievementsUnlocked = Column(Integer)
    created_at = Column(DateTime)

DB_URL = "postgresql+psycopg2://admin:admin@localhost:5433/demo_kafka_db"
engine = create_engine(DB_URL)

Base.metadata.create_all(engine)

CSV_PATH = "data/online_gaming_behavior_dataset.csv"
df = pd.read_csv(CSV_PATH)
df = df.drop(columns=["EngagementLevel"], errors="ignore")

MIN_SLEEP_SEC = 0
MAX_SLEEP_SEC = 10
MIN_ROWS = 1000
MAX_ROWS = 10000

print(
    f"Streaming random data: "
    f"sleep {MIN_SLEEP_SEC}-{MAX_SLEEP_SEC}s, "
    f"rows {MIN_ROWS}-{MAX_ROWS}"
)

while True:
    rows_per_batch = random.randint(MIN_ROWS, MAX_ROWS)
    sleep_sec = random.uniform(MIN_SLEEP_SEC, MAX_SLEEP_SEC)

    batch = df.sample(
        n=rows_per_batch,
        replace=True,
        random_state=None
    )

    batch["created_at"] = datetime.utcnow()

    batch.to_sql(
        name="player_input",
        con=engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=1000
    )

    print(
        f"Pushed {rows_per_batch} rows "
        f"| sleep {sleep_sec:.2f}s "
        f"| created_at={batch['created_at'].iloc[0]}"
    )

    time.sleep(sleep_sec)