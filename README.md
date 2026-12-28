# Task Manager API

FastAPI REST API: foydalanuvchi ro'yxatdan o'tishi, JWT orqali tizimga kirishi va o'z vazifalarini boshqarishi mumkin.

## Texnologiyalar
Python 3.13+, FastAPI, Pydantic, SQLAlchemy, SQLite/PostgreSQL, JWT, Git.

## O'rnatish (Git Bash)
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

`.env` ichidagi `SECRET_KEY` qiymatini uzun, tasodifiy maxfiy kalitga almashtiring.

## Ishga tushirish
```bash
uvicorn app.main:app --reload
```
Swagger: http://127.0.0.1:8000/docs

## Endpointlar
| Method | Path | Vazifa |
|---|---|---|
| POST | `/auth/register` | Ro'yxatdan o'tish |
| POST | `/auth/login` | Login va JWT olish |
| GET | `/users/me` | Joriy foydalanuvchi |
| PUT | `/users/me` | Profilni yangilash |
| POST | `/tasks/` | Vazifa yaratish |
| GET | `/tasks/` | Vazifalarni ko'rish |
| GET | `/tasks/{id}` | Bitta vazifa |
| PUT | `/tasks/{id}` | Vazifani yangilash |
| DELETE | `/tasks/{id}` | Vazifani o'chirish |

`GET /tasks/` query parametrlari: `status`, `priority`, `sort_deadline=asc|desc`, `skip`, `limit`.

Barcha task endpointlari JWT talab qiladi. Foydalanuvchi faqat o'z vazifalariga kira oladi.

## Testlar
```bash
pytest -q
```

## PostgreSQL
`.env` ichidagi `DATABASE_URL` ni PostgreSQL ulanish manziliga almashtiring. Render'da `DATABASE_URL` ni Environment Variables orqali kiriting. Maxfiy qiymatlarni GitHub'ga yuklamang.

## Testing

Run the automated tests:

```bash
python -m pytest -v
