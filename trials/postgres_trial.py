"""PostgreSQL trial (Coursework 1 tool exploration).

Checks that we can:
  1. connect to PostgreSQL using the settings in .env,
  2. create a results table,
  3. import the Faculty of Technology rows from the NSS spreadsheet,
  4. query theme positivity for one subject.

Run:  python trials/postgres_trial.py
"""
import os
import time

import pandas as pd
import psycopg
from dotenv import load_dotenv

load_dotenv()
NSS_FILE = os.environ.get("NSS_FILE", "data/NSS26_Summary_Taught_All_modes.xlsx")
FACULTY_CAH = ("CAH07", "CAH09", "CAH10", "CAH11")

conninfo = (
    f"host={os.environ['DB_HOST']} port={os.environ['DB_PORT']} dbname={os.environ['DB_NAME']} "
    f"user={os.environ['DB_USER']} password={os.environ['DB_PASSWORD']}"
)

df = pd.read_excel(NSS_FILE, sheet_name="CAH_level_3", header=3)
df = df[df["Subject code"].str.startswith(FACULTY_CAH)]
rows = [
    (r["Subject code"], r["Subject"], r["Level of study"], r["Question"],
     r["Responses"], r["Positivity measure (%)"], None if pd.isna(r["Benchmark (%)"]) else r["Benchmark (%)"])
    for _, r in df.iterrows()
]

with psycopg.connect(conninfo) as conn, conn.cursor() as cur:
    print("Connected to:", cur.execute("SELECT version()").fetchone()[0].split(",")[0])

    cur.execute("DROP TABLE IF EXISTS trial_result")
    cur.execute("""
        CREATE TABLE trial_result (
            subject_code   TEXT NOT NULL,
            subject_name   TEXT NOT NULL,
            level_of_study TEXT NOT NULL,
            question       TEXT NOT NULL,
            responses      NUMERIC,
            positivity     NUMERIC CHECK (positivity BETWEEN 0 AND 100),
            benchmark      NUMERIC,
            PRIMARY KEY (subject_code, level_of_study, question)
        )""")

    start = time.perf_counter()
    cur.executemany("INSERT INTO trial_result VALUES (%s, %s, %s, %s, %s, %s, %s)", rows)
    print(f"Imported {len(rows):,} rows in {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    result = cur.execute("""
        SELECT question, positivity, benchmark, positivity - benchmark AS difference
        FROM trial_result
        WHERE subject_name = %s AND level_of_study = 'All undergraduates' AND question LIKE 'Theme%%'
        ORDER BY question""", ("Software engineering",)).fetchall()
    print(f"Query took {(time.perf_counter() - start) * 1000:.1f} ms\n")

print(f"{'Theme':<45}{'Positivity':>11}{'Benchmark':>11}{'Diff':>7}")
for question, pos, bench, diff in result:
    print(f"{question[:44]:<45}{pos:>11}{bench:>11}{diff:>7}")
