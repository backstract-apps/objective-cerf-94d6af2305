

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-57170b815e9a4d109eb72eaf4aec6628-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5NDIzODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmNTlmLWE1MDEtNzE3NC05ZjVhLTgzNjEzMmZlNDYwOSJdfSwicnciOnsibnMiOlsiMDE5ZGY1OWYtYTUwMS03MTc0LTlmNWEtODM2MTMyZmU0NjA5Il19fSwicmlkIjoiMDAwNTUzMGMtY2UwZS00Yjk3LThhYWItODVmNzRkZmZmNGNhIn0.hOkY8Bw70cNDP0VET_HK2BT66EnR22OL-MJAVQDcWCOmul_Tna8W3N_dZMp8N6jyKgtDia8pqURFgVzU1f2JBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

