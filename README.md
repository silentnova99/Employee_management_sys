# Employee Management

Short description: A small Python project for employee management. See `app.py` for the application entry point and `MYSQL_SETUP.md` for database setup instructions.

**Prerequisites**
- Python 3.8+ installed
- MySQL server configured (see `MYSQL_SETUP.md`)

**Quick setup**
1. Create a virtual environment:
   - PowerShell: `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
2. Install dependencies (if `requirements.txt` exists):
   - `pip install -r requirements.txt`
3. Configure environment variables:
   - Copy ` .env.example` to `.env` and fill in values.
4. Run the app:
   - `python app.py`

**Generating `requirements.txt`**
If you already installed packages locally, run:

```
pip freeze > requirements.txt
```

**Git & GitHub**
- Initialize a repo: `git init`
- Add files: `git add .`
- Commit: `git commit -m "Initial commit"`
- Create remote and push (see the Project Push section below).

**Project Push (short)**
- If you have the GitHub CLI (`gh`):
  - `gh repo create <repo-name> --public --source=. --remote=origin --push`
- Or create a repo in the GitHub web UI and then:
  - `git remote add origin https://github.com/<username>/<repo>.git`
  - `git branch -M main`
  - `git push -u origin main`

**Secrets**
- Do NOT commit `.env` or credentials. Use `.env` for local secrets and add it to `.gitignore`.

**See also**
- `MYSQL_SETUP.md` — instructions for setting up MySQL for this app.
