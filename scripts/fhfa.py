"""Fetch the FHFA House Price Index master file and build data/fhfa-monthly.csv (US and census divisions,
purchase-only, monthly) and data/fhfa-states.csv (states, all-transactions, quarterly). Standard library only."""
import csv, io, os, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
URL = "https://www.fhfa.gov/hpi/download/monthly/hpi_master.csv"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"

raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8")
rows = list(csv.DictReader(io.StringIO(raw)))
assert rows and list(rows[0])[:10] == ["hpi_type", "hpi_flavor", "frequency", "level", "place_name", "place_id", "yr", "period", "index_nsa", "index_sa"], list(rows[0])

monthly = [r for r in rows if (r["hpi_type"], r["hpi_flavor"], r["frequency"], r["level"]) == ("traditional", "purchase-only", "monthly", "USA or Census Division")]
monthly.sort(key=lambda r: (r["place_id"] != "USA", r["place_id"], int(r["yr"]), int(r["period"])))
with open(os.path.join(ROOT, "data", "fhfa-monthly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "region", "region_code", "index_nsa", "index_sa"])
    for r in monthly:
        w.writerow([f"{r['yr']}-{int(r['period']):02d}-01", r["place_name"].replace(" Division", ""), r["place_id"], r["index_nsa"], r["index_sa"]])

states = [r for r in rows if (r["hpi_type"], r["hpi_flavor"], r["frequency"], r["level"]) == ("traditional", "all-transactions", "quarterly", "State")]
states.sort(key=lambda r: (r["place_id"], int(r["yr"]), int(r["period"])))
with open(os.path.join(ROOT, "data", "fhfa-states.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "state", "state_code", "index_nsa"])
    for r in states:
        w.writerow([f"{r['yr']}-{(int(r['period']) - 1) * 3 + 1:02d}-01", r["place_name"], r["place_id"], r["index_nsa"]])
print(len(monthly), "monthly rows;", len(states), "state rows")
