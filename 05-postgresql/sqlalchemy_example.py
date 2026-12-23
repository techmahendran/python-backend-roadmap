import os
from sqlalchemy import create_engine, String, Boolean, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/learning_db",
)
engine = create_engine(DATABASE_URL, echo=True)

class Base(DeclarativeBase):
    pass

class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

def create_tables():
    Base.metadata.create_all(engine)

def demo():
    create_tables()
    with Session(engine) as session:
        task = Task(title="Learn SQLAlchemy")
        session.add(task)
        session.commit()
        session.refresh(task)
        print(task.id, task.title)
        rows = session.scalars(select(Task)).all()
        print([(row.id, row.title) for row in rows])

if __name__ == "__main__":
    demo()
