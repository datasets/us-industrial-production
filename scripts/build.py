"""Build the US industrial production index and capacity utilization, monthly since 1919, from the Federal Reserve
Board's G.17 release (Industrial Production and Capacity Utilization), Data Download Program package.

Reads G17_data.xml (SDMX-ML compact, about 90 MB, inside the release zip) and keeps:
  IP.B50001.S      industrial production, total index, seasonally adjusted (2022 = 100)
  IP.B50001.N      the same, not seasonally adjusted
  IP.B00004.S      manufacturing (SIC) index, seasonally adjusted
  CAPUTL.B50001.S  capacity utilization, total industry, per cent (from 1967)
  CAPUTL.B00004.S  capacity utilization, manufacturing (SIC), per cent (from 1948)
Series appear in more than one dataset of the package with the same values; the build checks they agree.
Writes data/us-industrial-production.csv. Standard library only.
Run: python3 scripts/build.py [path/to/FRB_G17.zip]
"""
import csv
import io
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.federalreserve.gov/datadownload/Output.aspx?rel=G17&filetype=zip"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
SERIES = {"IP.B50001.S": "industrial_production", "IP.B50001.N": "industrial_production_nsa",
          "IP.B00004.S": "manufacturing_production", "CAPUTL.B50001.S": "capacity_utilization",
          "CAPUTL.B00004.S": "manufacturing_capacity_utilization"}


def main():
    if len(sys.argv) > 1:
        z = zipfile.ZipFile(sys.argv[1])
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=300).read()))
    data, current = {}, None
    for event, el in ET.iterparse(z.open("G17_data.xml"), events=("start", "end")):
        tag = el.tag.rsplit("}", 1)[-1]
        if event == "start" and tag == "Series":
            current = SERIES.get(el.get("SERIES_NAME"))
        elif event == "end" and tag == "Obs" and current:
            value = el.get("OBS_VALUE")
            if value not in (None, "", "ND"):
                month = el.get("TIME_PERIOD")[:7]
                cell = data.setdefault(month, {})
                v = value.strip()  # keep the source text exactly
                float(v)
                assert cell.get(current, v) == v, (month, current, cell[current], v)
                cell[current] = v
        elif event == "end" and tag == "Series":
            current = None
            el.clear()
    months = sorted(data)
    assert months[0] == "1919-01" and all(SERIES[s] in data[months[-1]] for s in ("IP.B50001.S",)), months[:2]
    with open(ROOT / "data" / "us-industrial-production.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", *SERIES.values()])
        for m in months:
            w.writerow([m, *(data[m].get(c, "") for c in SERIES.values())])
    print(f"{months[0]}..{months[-1]} ({len(months)} months)")


if __name__ == "__main__":
    main()
