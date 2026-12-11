#!/usr/bin/env python3
"""Download public drug-screening training data.

- GDSC2 fitted dose response (Sanger, release 8.5): LN_IC50 and AUC per cell line x drug
- GDSC screened compounds: targets and pathways
- Cell Model Passports model list: cancer type, MSI, DepMap (ACH-) IDs
- Cell Model Passports mutation summary: driver mutations per model

All saved under data/public/ (git-ignored). Sanger data are CC BY 4.0 / per site terms.
"""
from __future__ import annotations

import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data" / "public"
FILES = {
    "gdsc/GDSC2_fitted_dose_response.xlsx":
        "https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/GDSC2_fitted_dose_response_27Oct23.xlsx",
    "gdsc/compounds.csv":
        "https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/screened_compounds_rel_8.5.csv",
    "cmp/model_list.csv.gz": "https://cog.sanger.ac.uk/cmp/download/model_list_latest.csv.gz",
    "cmp/mutations_summary.csv.gz": "https://cog.sanger.ac.uk/cmp/download/mutations_summary_latest.csv.gz",
}


def main() -> None:
    for rel, url in FILES.items():
        dest = ROOT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size > 0:
            print(f"have {rel}")
            continue
        print(f"downloading {rel} ...")
        urllib.request.urlretrieve(url, dest)
        print(f"saved {rel} ({dest.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
