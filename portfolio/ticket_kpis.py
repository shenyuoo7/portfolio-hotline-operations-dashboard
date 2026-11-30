import json
import sqlite3

DATASET = """
WITH open_tickets AS (
  SELECT district, due_on FROM ticket
  WHERE opened_on <= :as_of
    AND (closed_on IS NULL OR closed_on > :as_of)
    AND (withdrawn_on IS NULL OR withdrawn_on > :as_of)
    AND (:district IS NULL OR district = :district)
)
SELECT district, COUNT(*) AS backlog,
       SUM(CASE WHEN due_on < :as_of THEN 1 ELSE 0 END) AS overdue
FROM open_tickets
GROUP BY district ORDER BY district
"""


def check():
    with sqlite3.connect(":memory:") as db:
        db.execute("""CREATE TABLE ticket (
            district TEXT, opened_on TEXT, due_on TEXT, closed_on TEXT, withdrawn_on TEXT
        )""")
        db.executemany("INSERT INTO ticket VALUES(?,?,?,?,?)", [
            ("North","2026-10-28","2026-10-30","2026-11-03",None),
            ("North","2026-10-30","2026-10-31",None,"2026-10-31"),
            ("South","2026-10-31","2026-11-07",None,None),
            ("South","2026-11-02","2026-11-08",None,None),
        ])
        when = "2026-11-01"
        city = db.execute(DATASET,{"as_of":when,"district":None}).fetchall()
        district = db.execute(DATASET,{"as_of":when,"district":"North"}).fetchall()
        assert city == [("North",1,1),("South",1,0)] and district == [("North",1,1)]
        return {"as_of":when,"city":city,"district":district}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
