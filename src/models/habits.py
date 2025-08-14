import enum
from datetime import datetime, date
from zoneinfo import ZoneInfo
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, DateTime, Date, Boolean, ForeignKey, UniqueConstraint, Index

from .base import Base

JAKARTA_TZ = ZoneInfo("Asia/Jakarta")

class CategoryEnum(str, enum.Enum):
    LEARNING = "Learning"
    PRACTICE = "Practice"
    WORK = "Work"
    CAREER = "Career"
    SELF_CARE = "Self Care"
    RESEARCH = "Research"
    HOBBY = "Hobby"
    EXERCISE = "Exercise"

class DifficultyEnum(str, enum.Enum):
    EASY = "1"
    MEDIUM = "2"
    INTERMEDIATE = "3"
    HARD = "4"
    EXPERT = "5"

class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    difficulty = Column(String(1), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(JAKARTA_TZ)
    )
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(JAKARTA_TZ),
        onupdate=lambda: datetime.now(JAKARTA_TZ)
    )


    # Relationship
    logs = relationship("HabitLog", back_populates="habit", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Habit(name='{self.name}', category='{self.category}', difficulty='{self.difficulty}')>"


class HabitLog(Base):
    __tablename__ = "habit_logs"

    id = Column(Integer, primary_key=True)
    habit_id = Column(Integer, ForeignKey("habits.id"), nullable=False)
    is_done = Column(Boolean, default=False)
    date = Column(Date, default=date.today)

    habit = relationship("Habit", back_populates="logs")

    __table_args__ = (
        UniqueConstraint("habit_id", "date", name="unique_habit_per_day"),
        Index("idx_date", "date"),
    )

    def __repr__(self):
        status = "Done" if self.is_done else "Not Done"
        return f"<HabitLog(habit='{self.habit.name}', date={self.date}, status={status})>"