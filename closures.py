# Counts closed public schools for each year, using the Urban Institute Education Data Portal (it serves the NCES Common Core of Data)
import time
import requests
import pandas as pd

BASE_URL = "https://educationdata.urban.org/api/v1/schools/ccd/directory/{year}/"
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}

# A school year is named by its fall year: 2021 means the 2021-22 school year.
FIRST_YEAR = 2009   # one extra year at the start, only used to spot schools that were already closed before 2010
LAST_YEAR = 2023    # the portal's school directory runs to 2023

# Step 1: one test request
test = requests.get(BASE_URL.format(year=2019), params={"school_status": 2}, headers=HEADERS, timeout=120)
print("Test for 2019 -> status:", test.status_code)
if test.status_code != 200:
    raise SystemExit("The portal is blocking this computer too. Stop here.")
test_json = test.json()
print("Schools marked closed in 2019:", test_json.get("count"))
print("Fields on a record:", list(test_json["results"][0].keys())[:20])
if test_json.get("count", 0) > 20000:
    raise SystemExit("The closed filter did not work. Send me the lines above.")

def get_closed_schools(year):
    url = BASE_URL.format(year=year)
    params = {"school_status": 2}
    rows = []
    while url:
        response = requests.get(url, params=params, headers=HEADERS, timeout=180)
        if response.status_code != 200:
            print(f"  {year}: the portal answered {response.status_code}")
            return None
        data = response.json()
        rows.extend(data["results"])
        url = data.get("next")   # big answers come in pages; this is the link to the next page
        params = None
        time.sleep(0.5)
    return rows

all_rows = []
for year in range(FIRST_YEAR, LAST_YEAR + 1):
    rows = get_closed_schools(year)
    if rows is None:
        continue
    print(f"{year}: {len(rows)} schools with status 'closed'")
    all_rows.extend(rows)

closed = pd.DataFrame(all_rows)
id_col = "ncessch" if "ncessch" in closed.columns else "ncessch_num"
closed["year"] = closed["year"].astype(int)
closed = closed.sort_values([id_col, "year"])
first_closed = closed.drop_duplicates(subset=id_col, keep="first")   # count each school once, in the first year it is closed
first_closed = first_closed[first_closed["year"] >= 2010]

national = first_closed.groupby("year").size().reset_index(name="closed_schools")
national["school_year"] = national["year"].astype(str) + "-" + ((national["year"] + 1) % 100).astype(str).str.zfill(2)
nces = {2010: 1741, 2011: 1692, 2012: 1394, 2013: 1644, 2014: 1336, 2015: 1070,
        2016: 1068, 2017: 1310, 2018: 1122, 2019: 1130, 2020: 865, 2021: 755}
national["nces_official"] = national["year"].map(nces)
print("\n", national[["school_year", "closed_schools", "nces_official"]].to_string(index=False))

state_col = "state_location" if "state_location" in first_closed.columns else "fips"
by_state = first_closed.groupby(["year", state_col]).size().reset_index(name="closed_schools")

national.to_csv("closures_by_year_urban.csv", index=False)
by_state.to_csv("closures_by_state_year.csv", index=False)
print("\nSaved closures_by_year_urban.csv and closures_by_state_year.csv in this folder.")