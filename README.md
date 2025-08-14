# CLI Habit Tracker

This project is a Command-Line Interface (CLI) Habit Tracker that allows users to create, track, and review daily habits. It provides an interactive menu to add habits, mark them as completed, view progress logs, and analyze habit statistics. The tracker stores data locally and includes features like searching logs by date, giving users a simple yet powerful tool to build and maintain positive routines.

## Requirements

- Python 3.11+
- SQL Alchemy
- Alembic
- virtualenv

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/TaraDesk/cli-habit-tracker.git
cd cli-habit-tracker
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Migrations

```bash
alembic init migrations
```

### 5. Configure `env.py`

* Open `migrations/env.py`
* Add at the top:

```python
from src.models.base import Base
```

* Set:

```python
target_metadata = Base.metadata
```

### 6. Set Database URL

* Open `alembic.ini`
* Change:

```bash
sqlalchemy.url = sqlite:///src/database/habits.db
```

### 7. Create Migration

```bash
alembic revision --autogenerate -m "Initial migration"
```

### 8. Apply Migration

```bash
alembic upgrade head
```

### 9. Run App

```bash
python main.py
```

## Usage

* **Main Menu** – Displays today’s date, the list of all habits, and their completion status for today.
* **Mark Today Habit** – Mark a selected habit as completed for the current day.
* **Add Habit** – Create a new habit to track.
* **View Habits** – View a monthly log of all recorded habits.
* **Habit Details** – View detailed statistics for a specific habit.
* **Search by Date** – View all habit logs for a specific date.
* **Quit** – Exit the application.

## Planned Features

Future updates will include:

* **Edit Habit** – Update the name or details of an existing habit.
* **Delete Habit** – Remove a habit and its records.
* **Export Data** – Save habit logs as CSV or JSON files.
* **Search by Habit Name** – Quickly find a habit’s history.
* **Multi-User Support** – Allow separate profiles within the same system.

## License

This project is licensed under the MIT License.
