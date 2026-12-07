# NSS Dashboard – Faculty of Technology

A dashboard for analysing **National Student Survey (NSS)** results for the Faculty of Technology at the University of Portsmouth.

Built by **Group 6D** for *Software Engineering Theory and Practice (M30819)*, 2026/27.

## Team

| Name | Role | Student Number |
|---|---|---|
| Min Paing Soe | Team Leader | UP2551595 |
| Min Thway Khant | Developer | UP2549778 |
| Roma | Developer | UP2556660 |
| Ayush Tainwala | Developer | UP2620483 |
| Edward | Developer | UP2518066 |

## What it does

- **Dean view:** faculty performance, trends over the years, and comparison with the university overall.
- **Head of School view:** school performance, every subject in the school, and comparison with other schools.
- **Course Leader view:** subject performance, theme → question drill-down, strong and weak points, and comparison with similar subjects.
- **Admin page:** log in, upload the yearly NSS spreadsheet, view datasets and the error log.

Everyone sees the dashboard first. Only the Admin team logs in.

Scope: CAH subject groups **CAH07, CAH09, CAH10 and CAH11** (Faculty of Technology). Data source: the OfS *NSS Summary Taught All modes* spreadsheet, one file per year.

## Tech stack

| Layer | Technology |
|---|---|
| Presentation | Streamlit, Plotly |
| Logic | Python 3.11+, pandas |
| Data | PostgreSQL (psycopg) |
| Testing | pytest, pytest-cov, Streamlit AppTest |
| CI | GitHub Actions |

## Project structure

```
nss-dashboard/
├── app.py                 # Streamlit entry point (navigation)
├── presentation/          # Views, charts, admin pages
├── logic/                 # Selection, analysis, aggregation, auth, dataset, logging
├── data/                  # Database connection, schema, structure & results managers
├── tests/                 # Automated tests
├── trials/                # Tool exploration (Coursework 1 evidence)
└── .github/workflows/     # CI: runs tests on every push
```

## Getting started

### 1. Clone and install

```bash
git clone <repo-url>
cd nss-dashboard
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set up the database

Copy the example settings and fill in your own values:

```bash
cp .env.example .env
```

Start PostgreSQL. Either:

- **With Docker:** `docker compose up -d`
- **Without Docker:** install PostgreSQL locally and create a database matching `DB_NAME` in your `.env`.

Then create the tables and the first Admin account:

```bash
python data/init_db.py
```

### 3. Run the dashboard

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

### 4. Load NSS data

Log in as Admin and upload the NSS spreadsheet on the Admin page. The real NSS files are **not** stored in this repository.

## Running tests

```bash
pytest                                  # run all tests
pytest --cov=. --cov-report=html        # with a coverage report in htmlcov/
```

Tests use a separate test database (`DB_NAME_TEST` in `.env`), so they never touch real data. Tests also run automatically on GitHub for every push and pull request.

## How we work

- `main` is always working code. Don't commit to it directly.
- Create a branch per feature: `feature/<short-name>`, e.g. `feature/aggregation-manager`.
- Open a pull request; at least one teammate reviews it before merging.
- Link each pull request to its GitHub issue (e.g. `Closes #4`).
- Commit messages: `feat:`, `fix:`, `test:`, `docs:`, `ci:`, `chore:` followed by a short description.

## AI use

Any AI-assisted code or documentation is declared in the coursework report, as required by the University's guidance on AI tools.

## License

MIT – see [LICENSE](LICENSE).
