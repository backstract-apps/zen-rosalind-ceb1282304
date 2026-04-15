

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1835b235485b44bda17aa6a2b5801860-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYyNTgxNzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5MTNjLWNiMDEtNzJmOC05ZTQ3LWQyMzU5MzU3MmJjMSJdfSwicnciOnsibnMiOlsiMDE5ZDkxM2MtY2IwMS03MmY4LTllNDctZDIzNTkzNTcyYmMxIl19fSwicmlkIjoiOWRlYjEzMmItZmNiZS00NzkwLWJjNGMtNWI0YWYxMmFhMjU0In0.D2mfxpFLB8nQBitRKDUOsE9uVa8kfSh2xK-oWABguxyiTXGxqG1tJ-VWGzncdNfLFlW35LM2IhWTxK31uKu_Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

