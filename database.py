import sqlite3
import pandas as pd

history = pd.read_csv("pairs_history.csv")
db = sqlite3.connect("monitor.db")
history.to_sql("checks", db, if_exists="replace", index=False)

query = """
SELECT pair,
       COUNT(*) AS times_checked,
       MAX(net) AS best_result,
       MIN(net) AS worst_result,
       SUM(net > 0) AS times_profitable
FROM checks
GROUP BY pair
"""
print(pd.read_sql(query, db).to_string(index=False))
db.close()