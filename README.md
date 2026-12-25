# Can Pakistan meet the nutritional needs of its growing population by 2050?

Code and data for the Group 6 term report, ENGG562/ENV462, LUMS.
Hafsah Nasir, Elizeh Faisal, Hamania Asim, Manaal Malik.

We ran the Pakistan FABLE Calculator eight times, once for every combination of two population, two diet and two productivity settings. This folder holds those eight runs, the tables taken from them, and the notebook that makes every figure in the report.

## Contents

| Path | What it is |
|---|---|
| `workbooks/` | The eight FABLE Calculator runs, S0 to S7 |
| `extract_data.py` | Copies the result tables from the workbooks into `data/` |
| `data/` | Six small CSV files, the only input to the notebook |
| `analysis.ipynb` | Makes Figures 1–10 and recomputes the model results quoted in the report |
| `figures/` | The ten figures, numbered as in the report |

## How to run

Tested with Python 3.11. From this folder:

```bash
pip install -r requirements.txt
python extract_data.py
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```

The second step can be skipped, because `data/` is already filled. You can also open `analysis.ipynb` and choose Run All. The last cell stops with an error if a quoted number or a consistency check fails.

## Scenarios

| | Population (UN) | Diet | Productivity |
|---|---|---|---|
| S0 | Medium | Current | Baseline |
| S1 | High | Current | Baseline |
| S2 | Medium | EAT-Lancet | Baseline |
| S3 | Medium | Current | High |
| S4 | High | EAT-Lancet | Baseline |
| S5 | High | Current | High |
| S6 | Medium | EAT-Lancet | High |
| S7 | High | EAT-Lancet | High |

To rerun a scenario in Excel, mark its row with an X in the `PATHWAYS selection` sheet, recalculate and save.

## Data

Column names are the ones used in the workbooks. Every file also has a `scenario` column.

| File | Workbook sheet | Columns and units |
|---|---|---|
| `national_nutrition.csv` | FOOD | Per person per day: `kcal_target` target calories, `kcal_feas` and `prot_feas` calories and protein (g) the model can supply, `kcal_MDER` minimum calorie need, `prot_rec_low` recommended minimum protein (g). `PoU` is undernourishment, % of people |
| `food_groups.csv` | FOOD | Per person per day by food group: `gr_calc` food (g), `kcal_calc` calories, `prot_calc` protein (g), `gr_healthy` healthy reference (g) |
| `land.csv` | LAND | Thousand hectares |
| `emissions.csv` | GHG | Mt CO₂e per year: total, agriculture, livestock, crops, net land-use change (`LandCO2`), biofuel savings |
| `population.csv` | SCENATHON_report | Million people |
| `model_checks.csv` | CHECK | The model's difference from historical data, as a fraction (0.43 = 43% above) |

## Limits

- All values are modelled national averages, not observations or forecasts.
- Fish, animal fat and "other" have 0 g of feasible food in the model, but it still assigns them nutrients from the target diet.
- We corrected one formula column for historical fat in the FOOD sheet. It affects no result in the report.

## Sources and AI use

The model is the FABLE Calculator (Mosnier et al., 2020), Pakistan version, update 51, as supplied with the course. Figures quoted from other sources are cited in the report. We used Claude (Anthropic) to write the code in this folder; the report has the full AI disclaimer.
