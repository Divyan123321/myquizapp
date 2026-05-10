# myquizapp

A Django REST Framework quiz API.

The API models quiz questions and choices, then exposes CRUD endpoints through DRF viewsets.

## Data Model

- `Question`
  - `text`
  - `created_at`
- `Choice`
  - Linked to a question
  - `text`
  - `is_correct`

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Run Locally

```bash
cd quiz
python -m pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

## Important Files

- `quiz/manage.py` - Django command runner.
- `quiz/quiz/` - Django project settings and URLs.
- `quiz/quizapp/models.py` - Question and choice models.
- `quiz/quizapp/serializers.py` - DRF serializers.
- `quiz/quizapp/views.py` - DRF viewsets.
