"""Turn data/raw.json (from build_data.py) into data.js, a compact file the web page loads."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
raw = json.load(open(os.path.join(HERE, "data", "raw.json")))


def rows(k):
    return [dict(zip(raw[k]["columns"], r)) for r in raw[k]["data"]]


YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
BUREAUS = {"EQUIFAX, INC.", "TRANSUNION INTERMEDIATE HOLDINGS, INC.", "Experian Information Solutions Inc."}

ISSUE_SHORT = {
    "Problem with a purchase shown on your statement": "Purchase problems",
    "Getting a credit card": "Getting a credit card",
    "Incorrect information on your report": "Incorrect report info",
    "Problem with a company's investigation into an existing problem": "Investigation problems",
    "Other features, terms, or problems": "Other features or terms",
    "Fees or interest": "Fees or interest",
    "Problem when making payments": "Making payments",
    "Closing your account": "Closing your account",
    "Advertising and marketing, including promotional offers": "Advertising and marketing",
    "Trouble using your card": "Trouble using your card",
    "Struggling to pay your bill": "Struggling to pay your bill",
    "Improper use of your report": "Improper use of your report",
    "Credit monitoring or identity theft protection services": "Credit monitoring or ID theft",
    "Problem with fraud alerts or security freezes": "Fraud alerts or freezes",
    "Unable to get your credit report or credit score": "Unable to get report or score",
    "Problem with credit report or credit score": "Credit report or score (old label)",
}
PRIORITY = {"Problem with a purchase shown on your statement", "Getting a credit card",
            "Incorrect information on your report",
            "Problem with a company's investigation into an existing problem"}
SUB_SHORT = {
    "Credit card company isn't resolving a dispute about a purchase on your statement": "Company not resolving the dispute",
    "Card was charged for something you did not purchase with the card": "Charged for something not purchased",
    "Overcharged for something you did purchase with the card": "Overcharged for something purchased",
}
NAMES = {
    "CAPITAL ONE FINANCIAL CORPORATION": "Capital One", "CITIBANK, N.A.": "Citibank",
    "JPMORGAN CHASE & CO.": "JPMorgan Chase", "SYNCHRONY FINANCIAL": "Synchrony",
    "EQUIFAX, INC.": "Equifax", "TRANSUNION INTERMEDIATE HOLDINGS, INC.": "TransUnion",
    "BANK OF AMERICA, NATIONAL ASSOCIATION": "Bank of America", "AMERICAN EXPRESS COMPANY": "Amex",
    "Experian Information Solutions Inc.": "Experian", "Bread Financial Holdings, Inc.": "Bread Financial",
    "DISCOVER BANK": "Discover", "WELLS FARGO & COMPANY": "Wells Fargo",
    "BARCLAYS BANK DELAWARE": "Barclays", "GOLDMAN SACHS BANK USA": "Goldman Sachs",
    "U.S. BANCORP": "U.S. Bancorp", "TD BANK US HOLDING COMPANY": "TD Bank",
    "NAVY FEDERAL CREDIT UNION": "Navy Federal", "CLGF Holdco 1, LLC": "CLGF Holdco 1",
    "Atlanticus Services Corporation": "Atlanticus", "UNITED SERVICES AUTOMOBILE ASSOCIATION": "USAA",
    "Chime Financial Inc": "Chime", "Block, Inc.": "Block", "TRUIST FINANCIAL CORPORATION": "Truist",
    "Paypal Holdings, Inc": "PayPal", "FIRST NATIONAL BANK OF OMAHA": "First National Bank of Omaha",
    "PNC Bank N.A.": "PNC Bank", "Synovus Bank": "Synovus Bank", "Avant Holding Company, Inc.": "Avant",
    "Continental Finance Company, LLC": "Continental Finance", "Self Financial Inc.": "Self Financial",
    "PENTAGON FEDERAL CREDIT UNION": "PenFed", "CITIZENS FINANCIAL GROUP, INC.": "Citizens",
    "FIFTH THIRD FINANCIAL CORPORATION": "Fifth Third", "ENCORE CAPITAL GROUP INC.": "Encore Capital",
    "ALLY FINANCIAL INC.": "Ally Financial", "Affirm Holdings, Inc": "Affirm",
    "Resurgent Capital Services L.P.": "Resurgent Capital", "HSBC NORTH AMERICA HOLDINGS INC.": "HSBC",
    "UPGRADE, INC.": "Upgrade", "BMO BANK NATIONAL ASSOCIATION": "BMO Bank",
    "Netspend Corporation": "Netspend", "FIRST PORTFOLIO SERVICING INC": "First Portfolio Servicing",
    "Portfolio Recovery Associates, LLC": "Portfolio Recovery Associates",
    "REGIONS FINANCIAL CORPORATION": "Regions", "Army and Air Force Exchange Service": "Army and Air Force Exchange",
    "OneMain Finance Corporation": "OneMain Finance", "Colony Brands, Inc.": "Colony Brands",
    "Credit Karma, LLC": "Credit Karma", "Klarna AB": "Klarna", "KEYCORP": "KeyCorp",
    "Prosper Marketplace, Inc.": "Prosper", "Kikoff Inc.": "Kikoff", "ROBINHOOD MARKETS INC.": "Robinhood",
    "Comerica": "Comerica", "SOFI TECHNOLOGIES, INC.": "SoFi", "ALLIANT CREDIT UNION": "Alliant Credit Union",
    "SANTANDER HOLDINGS USA, INC.": "Santander", "FinCo Services Inc DBA Current": "Current (FinCo)",
    "BBVA FINANCIAL CORPORATION": "BBVA", "CL Holdings LLC": "CL Holdings",
    "HUNTINGTON NATIONAL BANK, THE": "Huntington", "M&T BANK CORPORATION": "M&T Bank",
    "First Technology Federal Credit Union": "First Tech FCU", "BANCO POPULAR DE PUERTO RICO": "Banco Popular",
    "Winklevoss Exchange LLC": "Gemini (Winklevoss Exchange)", "COMMERCE BANK": "Commerce Bank",
    "FISERV FINXACT CORE": "Fiserv Finxact", "Incomm Holdings Inc.": "InComm",
    "Google Compare Credit Cards Inc.": "Google Compare Credit Cards", "Marlette Funding, LLC": "Marlette Funding",
    "OPORTUN FINANCIAL CORPORATION": "Oportun", "Mercury Financial Intermediate LLC": "Mercury Financial",
    "Social Finance, Inc.": "Social Finance", "All other companies": "All other companies",
}

company_rows = rows("company")
totals = {}
for r in company_rows:
    totals[r["company"]] = totals.get(r["company"], 0) + r["n"]
missing = [c for c in totals if c not in NAMES]
assert not missing, missing

companies = sorted(totals, key=lambda c: (c == "All other companies", -totals[c]))
cidx = {c: i for i, c in enumerate(companies)}
issues = sorted({r["issue"] for r in company_rows},
                key=lambda i: -sum(r["n"] for r in company_rows if r["issue"] == i))
iidx = {i: k for k, i in enumerate(issues)}
subs = list(SUB_SHORT)
sidx = {s: k for k, s in enumerate(subs)}

pop = rows("population")
states = sorted(pop, key=lambda p: p["state_name"])
stidx = {p["state"]: k for k, p in enumerate(states)}

data = {
    "years": YEARS,
    "issues": [{"name": i, "short": ISSUE_SHORT[i], "priority": i in PRIORITY} for i in issues],
    "companies": [{"raw": c, "name": NAMES[c], "bureau": c in BUREAUS, "total": totals[c]} for c in companies],
    "subs": [SUB_SHORT[s] for s in subs],
    # [company, issue, year, n, timely_yes, timely_no, explanation, non_monetary, monetary]
    "company": [[cidx[r["company"]], iidx[r["issue"]], YEARS.index(r["year"]),
                 r["n"], r["ty"], r["tn"], r["ex"], r["nm"], r["mo"]] for r in company_rows],
    # [company, sub_issue, year, n, explanation, non_monetary, monetary]
    "purchase": [[cidx[r["company"]], sidx[r["sub"]], YEARS.index(r["year"]),
                  r["n"], r["ex"], r["nm"], r["mo"]] for r in rows("purchase")],
    "states": [{"code": p["state"], "name": p["state_name"],
                "pop": [p[f"pop_{y}"] for y in YEARS]} for p in states],
    # [state, issue, year, n]
    "state": [[stidx[r["state"]], iidx[r["issue"]], YEARS.index(r["year"]), r["n"]] for r in rows("state")],
    # [group, issue, n, timely_yes, timely_no, explanation, non_monetary, monetary]
    "tags": [[r["grp"], iidx[r["issue"]], r["n"], r["ty"], r["tn"], r["ex"], r["nm"], r["mo"]]
             for r in rows("tags")],
    "total": raw["check"]["data"][0][0],
}

js = "// Generated by pack_data.py from BigQuery (ba777-group9.team9). Do not edit by hand.\nconst DATA = " \
     + json.dumps(data, separators=(",", ":")) + ";\n"
open(os.path.join(HERE, "data.js"), "w").write(js)
print("wrote data.js", len(js) // 1024, "KB;", len(companies), "companies,", len(states), "states")
