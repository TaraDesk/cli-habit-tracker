from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Import the models so alembic could detect the change
from .habits import Habit, HabitLog