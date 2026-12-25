"""Copy the result tables used in the report from the eight FABLE workbooks into data/*.csv.

Run from this folder: python extract_data.py
The workbooks are only read, never changed. Values are the results Excel saved in each file;
nothing is recalculated here. Column names are the ones used in the workbooks.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import warnings

import openpyxl
import pandas as pd

HERE = Path(__file__).resolve().parent

# output file: (sheet, cell range with the header in the first row, columns to keep)
TABLES = {
    "national_nutrition": ("FOOD", "K14:AD25", ["YEAR", "kcal_target", "kcal_feas", "prot_feas", "kcal_MDER", "prot_rec_low", "PoU"]),
    "food_groups": ("FOOD", "K34:Z221", ["PROD_GROUP", "YEAR", "gr_calc", "kcal_calc", "prot_calc", "gr_healthy"]),
    "land": ("LAND", "K16:AI27", ["Year", "Cropland", "Pasture", "Forest", "TOTAL"]),
    "emissions": ("GHG", "K15:AN26", ["Year", "TotalCO2e", "AgriCO2e", "LiveCO2e", "CropCO2e", "LandCO2", "BiofuelSavings"]),
    "population": ("SCENATHON_report", "A11:D22", ["Year", "Population"]),
}


def read_workbook(path):
    warnings.filterwarnings("ignore")  # openpyxl warns about Excel features it skips
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    out = {}
    for name, (sheet, cells, columns) in TABLES.items():
        header, *rows = [[c.value for c in row] for row in wb[sheet][cells]]
        table = pd.DataFrame(rows, columns=header)[columns].rename(columns={"YEAR": "Year"})
        table.insert(0, "scenario", path.name[:2])
        out[name] = table
    # The model's own comparison with historical data (0.43 means 43% above the observed value)
    rows = [[c.value for c in row] for row in wb["CHECK"]["B17:D29"]]
    checks = pd.DataFrame(rows, columns=["check", "difference_2000_2020", "difference_2020"])
    checks.insert(0, "scenario", path.name[:2])
    out["model_checks"] = checks
    wb.close()
    return out


def main():
    paths = sorted((HERE / "workbooks").glob("S[0-7]_*.xlsx"))
    assert len(paths) == 8, f"expected 8 workbooks, found {len(paths)}"
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(read_workbook, paths))
    (HERE / "data").mkdir(exist_ok=True)
    for name in results[0]:
        table = pd.concat([r[name] for r in results], ignore_index=True)
        table.to_csv(HERE / "data" / f"{name}.csv", index=False)
        print(f"data/{name}.csv: {len(table)} rows")


if __name__ == "__main__":
    main()
