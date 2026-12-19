# Data Explorer: Titanic Dataset

A beginner data-science project in Python. It loads the Titanic passenger data, cleans the missing values, and uses charts to find out who was more likely to survive.

## Features
- Downloads and explores the dataset (`head`, `info`, `describe`, missing values)
- Cleans the data: drops a mostly empty column, fills missing ages with the median, fills missing ports with the most common value
- Calculates survival rates with `groupby`
- Draws and saves charts with Matplotlib

## Key findings
- **Sex:** about 74% of women survived, compared with about 19% of men.
- **Ticket class:** survival fell from about 63% (1st class) to 47% (2nd) and 24% (3rd).
- **Both together:** almost all 1st-class women survived, while men in 2nd and 3rd class had the lowest survival rates.

## Charts

![Survival rate by sex](charts/survival_by_sex.png)
![Survival rate by ticket class](charts/survival_by_class.png)
![Survival rate by class and sex](charts/survival_class_sex.png)
![Passenger age distribution](charts/age_histogram.png)

## Data cleaning decisions
| Column | Problem | Decision | Reason |
|--------|---------|----------|--------|
| `deck` | 77% missing | dropped | too little data to fill honestly |
| `age` | 177 missing | filled with the median | the median is not pulled by extreme ages |
| `embarked`, `embark_town` | 2 missing | filled with the most common value | only 2 rows affected |

**Limitation:** filling 177 ages with one value creates the tall spike near age 28 in the age histogram. It comes from the cleaning step and is not a real pattern in the data.

## How to run
1. Clone the repository:
   ```
   git clone https://github.com/PatelJay26/data-explorer.git
   cd data-explorer
   ```
2. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
3. Run the scripts in order:
   ```
   python explore.py
   python clean.py
   python charts.py
   ```

## Project structure
| File | Purpose |
|------|---------|
| `explore.py` | downloads the data and prints a first look |
| `clean.py` | cleans the data and prints survival rates |
| `charts.py` | creates the charts in the `charts/` folder |
| `titanic.csv`, `titanic_clean.csv` | raw and cleaned data |

## What I learned
- Exploring a dataset with Pandas (`head`, `info`, `describe`, `isna`)
- Handling missing values and explaining each decision
- Using `groupby` and `unstack` to compare groups
- Drawing bar charts and histograms with Matplotlib
- Working with Git branches, pull requests and merges