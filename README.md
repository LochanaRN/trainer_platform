# Trainer Management Platform

A modular, server-side rendered (SSR) **Trainer Management Platform** built with Python, Flask, Flask-SQLAlchemy, Flask-Login, Flask-WTF, Bootstrap 5, and Jinja2.

---

## Local Setup Instructions

1. **Create and activate a virtual environment**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Copy `.env.example` to `.env` and update `SECRET_KEY` and `DATABASE_URL` as needed:
   ```powershell
   Copy-Item .env.example .env
   ```

4. **Initialize database & seed initial accounts**
   ```powershell
   python seed.py
   ```
   Default Phase 1 seed accounts:
   - **Admin:** `admin` / `Admin@12345`
   - **Manager:** `manager` / `Manager@12345`
   - **Trainer:** `trainer1` / `Trainer@12345`

5. **Run the application locally**
   ```powershell
   python run.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

6. **Run automated tests**
   ```powershell
   pytest -v
   ```

## Switching from SQLite to MySQL

Update `DATABASE_URL` in `.env` (using `PyMySQL`, included in `requirements.txt`):
```env
DATABASE_URL=mysql+pymysql://db_user:db_password@localhost:3306/trainer_platform?charset=utf8mb4
```
Then run Flask-Migrate commands:
```powershell
flask db upgrade
python seed.py
```
