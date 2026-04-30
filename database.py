

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-07fc4f972b4b40dc9a320cd13f3af1da-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc1NDMwMjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRkZGQyLTAwMDEtN2Q2Mi05OWE5LWIyMjQ2YmM0OTQ2NiJdfSwicnciOnsibnMiOlsiMDE5ZGRkZDItMDAwMS03ZDYyLTk5YTktYjIyNDZiYzQ5NDY2Il19fSwicmlkIjoiZDFiODI5NzMtZWViOC00MzgyLTk4MGYtNmIzNGYzMTBjYzRmIn0.lAqBXPVf3Ept6tbDtrWHo_AbQkuVevKJVLQHmNpuMYeAzlVYy6pbBhLXwqK3jPHqaCCqq8mTiRWT4S4stXMnAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

