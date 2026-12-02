import sqlite3, pathlib, pandas as pd
root = pathlib.Path(__file__).parent
con = sqlite3.connect(root/"energy.db")
for f in sorted((root/"sql").glob("0[1-9]_*.sql")):
    print("\n==", f.name); print(pd.read_sql(f.read_text(), con).to_string(index=False))
