## Project Description:

    Internship application tracker that allows students to create, update, and delete applications. Also
    also allows users to view a report breaking down the percentage of their applications in each season
    that for each status.

## Instructions to Run:

    - pip install -r requirements.txt
    - python manage.py migrate
    - python manage.py seed_data
    - python manage.py runserver

## Database Design:

    Company(
        id PK,
        name UNIQUE
    )

    Position(
        id PK,
        position UNIQUE
    )   

    Location(
        id PK,
        city,
        state,
        UNIQUE(city, state)
    )

    Season(
        id PK,
        season UNIQUE
    )

    Status(
        id PK,
        status UNIQUE
    )

    WorkMode(
        id PK,
        mode UNIQUE
    )

    Application(
        id PK,
        company_id FK → Company(id),
        position_id FK → Position(id),
        location_id FK → Location(id),
        season_id FK → Season(id),
        status_id FK → Status(id),
        mode_id FK → WorkMode(id)
    )

## Tech Stack:

    - Python
    - Django
    - SQLite
    - HTML
    - Bootstrap
