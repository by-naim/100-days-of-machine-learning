# ML Pipeline — current practice

This folder contains your original, unfinished notebooks. Their code and outputs are preserved, including the saved error.

1. [Manual preprocessing and training draft](manual_preprocessing_training_draft.ipynb)
2. [Manual prediction draft](manual_prediction_draft.ipynb)

The first notebook currently demonstrates **manual preprocessing**, not a fitted scikit-learn Pipeline. Work through the comparison before treating the exercise as complete.

## What went wrong

- Training currently encodes Sex but omits `x_train_sex` and `x_test_sex` from the concatenation used to train/predict.
- The saved `embarked.pkl` declares six input features, although the current training cell fits on a single imputed Embarked column. This is a stale/inconsistent artifact, not a reshape problem. The saved classifier expects 17 transformed features. The original files are [archived](../../../archive/ml-pipeline-models/README.md); do not load them for new predictions.
- The prediction input had six raw values `[2, "male", 31.0, 0, 0, 10.5]`. It omits Embarked, so the last value is Fare (10.5), not the port of embarkation.
- Both learned imputers, both encoders, and the model need identical feature order in training and inference. Saving individual components easily leads to mismatches.

## Step 1: fix the manual draft yourself

The original Titanic CSV is not part of the repository. Keep your own `titanic.csv` inside [datasets](../../../datasets/README.md); change the training notebook's CSV path to that file (e.g. `../../../datasets/titanic.csv` when running from this notebook directory). Open the two draft notebooks from this folder so their relative paths agree. Do not expose a confidential dataset.

- Start with a fresh kernel; train only on the training split. Include the encoded Sex features in both concatenations, in exactly the same order.
- The target is `Survived`; the seven raw inputs are `Pclass, Sex, Age, SibSp, Parch, Fare, Embarked`. Check the raw column order first rather than assuming an index. A synthetic passenger could have Embarked = "S".
- Inspect `ohe_embarked.n_features_in_` after training (should be 1). Ensure `clf.n_features_in_` equals the number of transformed columns.
- Use the fitted age and embarkation imputers at prediction time as well. Do not fit on the test set.
- If you want to save manual artifacts, refit and generate fresh local files in `models/` (Git-ignored); the historical files are not useful to the corrected version.

## Step 2: understand the combined Pipeline

Run this small **synthetic** example locally before you return to the full Titanic data. It intentionally has missing values and an unseen category at prediction time. It demonstrates the mechanism, not model accuracy on real passengers.

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

X_train = pd.DataFrame({
    "Pclass": [1, 3, 2, 3, 1, 2],
    "Sex": ["female", "male", "female", "male", "male", "female"],
    "Age": [25, 40, np.nan, 20, 60, 30],
    "SibSp": [0, 1, 0, 2, 0, 1],
    "Parch": [0, 0, 1, 1, 0, 0],
    "Fare": [90., 15., 35., 8., 70., 28.],
    "Embarked": ["S", "S", "C", np.nan, "S", "C"]
})
y_train = [1, 0, 1, 0, 0, 1]

numeric = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
categorical = ["Sex", "Embarked"]
preprocessor = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), numeric),
    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical)
])
pipe = Pipeline([
    ("preprocess", preprocessor),
    ("model", DecisionTreeClassifier(random_state=42))
])
pipe.fit(X_train, y_train)

new_passenger = pd.DataFrame([{
    "Pclass": 2, "Sex": "male", "Age": 31.0,
    "SibSp": 0, "Parch": 0, "Fare": 10.5,
    "Embarked": "Q"
}])
print(pipe.predict(new_passenger))
print(pipe.named_steps["preprocess"].transform(new_passenger).shape)
```

Try changing Age to `np.nan`, try an unseen Embarked category, and reverse the DataFrame's column order. Explain why the Pipeline still accepts named columns and why its imputation and encoding must be fitted on training data. Then replace the synthetic data with a real train/test split and evaluate it yourself.

`fit` learns missing-value statistics, category vocabulary and tree parameters. `predict` reuses the fitted preprocessing automatically. Scaling is not needed for this decision tree. Use `joblib.dump(pipe, ...)` only after fitting and validating the full pipeline; load only trusted files from compatible versions.
