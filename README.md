# Data Science Python Practice

A collection of Python notebooks from my Data Science coursework, covering exploratory analysis, statistical inference, preprocessing and fundamental machine learning techniques.

| Notebook | Topics |
| --- | --- |
| Assignment 01 | Employee data cleaning, summary statistics, scaling and aggregations |
| Assignment 02 (two distinct versions) | Synthetic media data analysis, cleaning, visualizations and hypothesis testing |
| Assignment 03 | Statistical inference, correlation, bootstrap and regression-related exercises |
| Assignment 05 | Customer churn preprocessing, classification, model comparison |
| Practice: regression/classification | Synthetic example data, regression, classification and gradient descent |
| Practice: regression explorations | Linear/logistic regression exercises, model evaluation, decision trees |
| [Practice: data science fundamentals](notebooks/practice-data-science-fundamentals.ipynb) | Python, NumPy, pandas, preprocessing, EDA, significance tests and multiple linear regression on synthetic data |
| [Practice: Titanic fare statistics](notebooks/practice-titanic-fare-statistics.ipynb) | Dataset inspection and descriptive statistics on passenger fares |
| [Practice: employee exploration and NumPy](notebooks/practice-employee-exploration-numpy.ipynb) | Early data exploration, date/gender normalization and a Python-list versus NumPy summation timing exercise |

## Local run setup

Clone the repository (or download its ZIP and open the extracted folder):

```sh
git clone https://github.com/fahadjavaid114/Data-Science-Python-Practice.git
cd Data-Science-Python-Practice
```


Install Python 3 and the dependencies:

```sh
python -m pip install -r requirements.txt
jupyter notebook
```

Use the repository root as working directory, and provide suitably licensed, non-sensitive datasets independently when needed:

- Assignment 01: `data/Employee.csv`, `data/employee_training_dataset.csv`.
- Assignment 02: `data/pakistan-media-dataset-synthetic.csv`.
- Assignment 03: `data/pakwheels.csv`, `data/gdp_per_capita.csv`, `data/Human Development Index - Full.csv`, `data/mtcars.csv`.
- Assignment 05: `WA_Fn-UseC_-Telco-Customer-Churn.csv` (repository root).
- Regression explorations: `data/dugongs.csv` for the corresponding section.
- Titanic fare statistics: `data/Titanic-Dataset.csv` (requires a `Fare` column).
- Employee exploration: `data/Employee.csv` (requires `Gender`, `Joining_Date`) and `data/employee_training_dataset.csv`.
- The additional fundamentals notebook generates its own synthetic data and a temporary CSV example.

Match the expected schema in each notebook; datasets are not distributed here. Output cells and historical result narratives were removed, private paths switched to relative inputs, and setup-specific notebook magic removed in favor of the dependency list. No accuracy or statistical result is asserted by this repository.

## Validation

All saved code cells passed Python syntax checking. The seven previously archived notebooks were not executed end to end because the original input files were not redistributed; execution can require data and adjustments for the intended environment. The practice notebooks are archived exploratory work and may contain cells intended for independent experimentation.

The three additional practice notebooks have an offline regression test suite using generated synthetic inputs in temporary directories:

```sh
python -m unittest discover -s tests -v
```

The tests validate notebook structure and execute code cells in sequence. This demonstrates the workflows without redistributing or relying on the original private/local CSV files. It is not a claim about real-dataset results.

## Archive curation

The early employee setup-only notebook is a strict subset of the employee exploration notebook, and the separately saved employee assignment contains the same substantive source already in Assignment 01, so these were not duplicated. The trailing unfinished `df=pd.re` fragment was not imported. The additional study notes were preserved with empty outputs and portable input paths; the synthetic correlation example was corrected to derive both variables from shared signal, as its explanation intended. Historical package-install cells were removed in favor of the requirements file.

## Credits

Fahad Javaid — coursework collection. Assignment 02 was completed with Muhammad Sohaib; both genuinely distinct saved variants are included. Practice notebooks are retained as study material from the course archive, not claimed as exclusively authored. Repository organization and documentation prepared with ChatGPT.

The separately published Student Performance Predictor project is intentionally excluded.
