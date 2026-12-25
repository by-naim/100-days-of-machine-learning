# 100 Days of Machine Learning

Personal machine-learning study notes, Jupyter notebooks, and practical experiments inspired by CampusX's 100 Days of ML. The folders follow a concept-based sequence instead of scattered day numbers.

## Repository contribution activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <img alt="365-day contribution graph for this repository only, with green shades showing daily commit counts" src="assets/contributions-light.svg">
</picture>

The graph counts owner-attributed non-merge commits reachable from `main` during the latest 365 days in Asia/Dhaka. Other repositories, graph-maintenance commits and bot-only contributions are not counted. Shade levels: 0, 1, 2–3, 4–5, 6+ commits per day. It updates after pushes to `main` and daily via GitHub Actions. Git author attribution is not proof of manual authorship; the known assistant organization commit is explicitly excluded.

## Learning notebook index

| Section | Topics |
|---|---|
| **01 · ML Fundamentals** | [ML introduction and learning types](notebooks/01-ml-fundamentals/introduction_to_machine_learning.ipynb) · [Batch, online, offline and instance-based learning](notebooks/01-ml-fundamentals/batch_online_and_instance_based_learning.ipynb) |
| **02 · NumPy** | [NumPy introduction](notebooks/02-numpy/numpy_introduction.ipynb) · [Tensors and dimensions](notebooks/02-numpy/tensors_and_dimensions.ipynb) |
| **03 · Data Loading** | [Working with CSV](notebooks/03-data-loading/working_with_csv.ipynb) · [CSV reference notes](docs/notes/working_with_csv.md) |
| **04 · Exploratory Data Analysis** | [IPL dataset exploration](notebooks/04-exploratory-data-analysis/ipl_dataset_exploration.ipynb) · [IPL EDA](notebooks/04-exploratory-data-analysis/ipl_exploratory_analysis.ipynb) · [Organization statistics EDA](notebooks/04-exploratory-data-analysis/organization_statistics_eda.ipynb) · [Titanic univariate analysis](notebooks/04-exploratory-data-analysis/titanic_univariate_analysis.ipynb) · [Titanic profiling](notebooks/04-exploratory-data-analysis/titanic_profiling.ipynb) · [Titanic preprocessing (draft)](notebooks/04-exploratory-data-analysis/titanic_preprocessing_draft.ipynb) |
| **05 · Feature Preprocessing** | [Standard scaling](notebooks/05-feature-preprocessing/standard_scaling.ipynb) · [Wine quality dataset loading](notebooks/05-feature-preprocessing/wine_quality_dataset_loading.ipynb) · [One-hot encoding](notebooks/05-feature-preprocessing/one_hot_encoding.ipynb) · [ColumnTransformer](notebooks/05-feature-preprocessing/column_transformer.ipynb) |
| **06 · Classification** | [Placement prediction with logistic regression](notebooks/06-classification/placement_logistic_regression.ipynb) |
| **07 · Regression** | [Linear and Ridge regression on diabetes data](notebooks/07-regression/linear_and_ridge_regression_diabetes.ipynb) |

This index has **17 learning notebooks** and one separate [interactive repository guide](docs/repository_guide.ipynb). Sections reflect existing notebook contents, not a claim that 100 days or a complete curriculum have been finished.

## Repository layout

```text
100-days-of-machine-learning/
├── notebooks/
│   ├── 01-ml-fundamentals/
│   ├── 02-numpy/
│   ├── 03-data-loading/
│   ├── 04-exploratory-data-analysis/
│   ├── 05-feature-preprocessing/
│   ├── 06-classification/
│   └── 07-regression/
├── datasets/       # Included TSV, local dataset instructions
├── docs/           # Guide, notes, old-to-new notebook map
├── projects/       # Existing Flask placement prediction demo
├── reports/        # Historical Titanic profiling report
├── archive/        # Empty placeholder, editor snippet, OS notes
└── requirements.txt
```

## Quick start

From the repository root with a compatible Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

Or activate your existing Conda environment and install missing packages there. Select the same Python environment as your Jupyter kernel. Optional dependencies: `mlxtend` for decision-region plots, `kagglehub` for the Kaggle examples, and `ydata-profiling` for the profiling notebook (check supported Python versions).

For data-dependent notebooks, put the original files in [datasets/](datasets/README.md). Local CSVs remain Git-ignored as before. Notebooks with local data paths now locate the repository rather than using an author's machine-specific absolute paths. The wine-quality notebook uses the returned Kaggle download directory; the Titanic notebook reuses the same downloaded CSV.

## Projects and study notes

- [Placement prediction demo](projects/placement-prediction/README.md) — local Flask example; existing model artifact preserved, not a validated production predictor.
- [ML fundamentals notes](docs/notes/introduction_to_machine_learning.md)
- [Historical profiling report](reports/README.md)
- [Original filenames → new paths](docs/notebook-migration.md)
- [Preserved non-notebook files](archive/README.md)

### Known study-log limitations

These are the original learning exercises, not fully validated production pipelines. Saved results are retained from earlier sessions; code and outputs may differ. The dataset-dependent notebooks require the original missing CSVs and may contain unfinished cells. In particular, the IPL EDA has an incomplete drop operation, the Titanic preprocessing draft does not yet train a model, and the manual preprocessing section of the ColumnTransformer notebook fits transforms on its test data (fit only on train when evaluating). The diabetes regression notebook prints MAE under the label MSE. These historical algorithm issues are not silently rewritten as part of the folder organization.

**Learn by Understanding. Master by Implementing. Validate by Solving.**
