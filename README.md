# Ghana Food Market Analysis

Monthly food prices (2007–2026) for 44 Ghanaian markets: cleaning, analysis and price prediction.

## Project structure

```
data/
  raw/                  original dataset (never edited)
  processed/            cleaned data produced by the notebook
notebooks/
  Ghana_Food_Cleaning.ipynb   cleans raw data -> data/processed/cleaned_food_prices.csv
src/                    Python scripts
models/                 saved trained models
requirements.txt        Python packages
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

1. Run `notebooks/Ghana_Food_Cleaning.ipynb` top to bottom (select the `.venv` kernel).
