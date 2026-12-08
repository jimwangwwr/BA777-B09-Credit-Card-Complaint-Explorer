"""Export the tables the B09 front end needs from BigQuery and write them to data.js.

Same table and definitions as the notebook:
- source table: ba777-group9.team9.complaints_clean (313,144 credit card complaints, 2020-2025)
- known responses = closed with explanation, non-monetary relief or monetary relief
- timely rate = 'Yes' / ('Yes' + 'No')
- state rates use ba777-group9.team9.state_population (Census NST-EST2025)
"""
import json
import os

import pydata_google_auth
from google.cloud import bigquery

HERE = os.path.dirname(os.path.abspath(__file__))
cred = pydata_google_auth.get_user_credentials(
    ["https://www.googleapis.com/auth/bigquery"], use_local_webserver=False)
cl = bigquery.Client(project="ba777-group9", credentials=cred)
T = "`ba777-group9.team9.complaints_clean`"
POP = "`ba777-group9.team9.state_population`"
MIN_COMPANY = 100  # companies with fewer complaints are grouped as "All other companies"

COUNTS = """
  COUNT(*) AS n,
  COUNTIF(timely_response = 'Yes') AS ty,
  COUNTIF(timely_response = 'No') AS tn,
  COUNTIF(company_response = 'Closed with explanation') AS ex,
  COUNTIF(company_response = 'Closed with non-monetary relief') AS nm,
  COUNTIF(company_response = 'Closed with monetary relief') AS mo"""

Q = {
    # every company with 100+ complaints, by issue and year
    "company": f"""
WITH big AS (SELECT company FROM {T} GROUP BY company HAVING COUNT(*) >= {MIN_COMPANY})
SELECT IF(company IN (SELECT company FROM big), company, 'All other companies') AS company,
       issue_group AS issue, complaint_year AS year, {COUNTS}
FROM {T} GROUP BY 1, 2, 3""",
    # purchase disputes by company, sub-issue and year
    "purchase": f"""
WITH big AS (SELECT company FROM {T} GROUP BY company HAVING COUNT(*) >= {MIN_COMPANY})
SELECT IF(company IN (SELECT company FROM big), company, 'All other companies') AS company,
       sub_issue AS sub, complaint_year AS year, {COUNTS}
FROM {T}
WHERE issue_group = 'Problem with a purchase shown on your statement'
GROUP BY 1, 2, 3""",
    # states (only codes that have a population row) by issue and year
    "state": f"""
SELECT c.state, c.issue_group AS issue, c.complaint_year AS year, COUNT(*) AS n
FROM {T} AS c JOIN {POP} AS p ON c.state = p.state
GROUP BY 1, 2, 3""",
    "population": f"SELECT * FROM {POP}",
    # customer tags (Older American / Servicemember) by issue
    "tags": f"""
SELECT CASE WHEN tags = 'Older American' THEN 'Older American'
            WHEN tags = 'Servicemember' THEN 'Servicemember'
            WHEN tags = 'Older American, Servicemember' THEN 'Both'
            ELSE 'No tag' END AS grp,
       issue_group AS issue, {COUNTS}
FROM {T} GROUP BY 1, 2""",
    # check totals
    "check": f"SELECT COUNT(*) AS n FROM {T}",
}

out = {}
for name, sql in Q.items():
    df = cl.query(sql).to_dataframe()
    out[name] = json.loads(df.to_json(orient="split", index=False))
    print(name, len(df))

with open(os.path.join(HERE, "data", "raw.json"), "w") as f:
    json.dump(out, f)
print("wrote data/raw.json")
