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

## Run locally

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

Match the expected schema in each notebook; datasets are not distributed here. Output cells and historical result narratives were removed, private paths switched to relative inputs, and setup-specific notebook magic removed in favor of the dependency list. No accuracy or statistical result is asserted by this repository.

## Validation

All saved code cells passed Python syntax checking. Notebooks were not executed end to end because the original input files were not redistributed; execution can require data and adjustments for the intended environment. The practice notebooks are archived exploratory work and may contain cells intended for independent experimentation.

## Credits

Fahad Javaid — coursework collection. Assignment 02 was completed with Muhammad Sohaib; both genuinely distinct saved variants are included. Practice notebooks are retained as study material from the course archive, not claimed as exclusively authored. Repository organization and documentation prepared with ChatGPT.

The separately published Student Performance Predictor project is intentionally excluded.
