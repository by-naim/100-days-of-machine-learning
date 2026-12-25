# Historical ML pipeline artifacts

These are the three original files from `ML_Pipeline/models/`. They are retained unchanged for provenance, **not validated deployment models**. Static pickle opcode inspection (no deserialization) found these declared scikit-learn 1.7.2 attributes:

| Artifact | Recorded expected input features |
|---|---:|
| `ohe_sex.pkl` | 1 |
| `embarked.pkl` | 6 (incorrect for one raw Embarked column) |
| `clf.pkl` | 17 |

Do not load these files to make new predictions. Pickle can execute code when loaded, and even trusted pickles may be incompatible across scikit-learn versions. Refit on your own training data and save the complete fitted preprocessing/model pipeline as one local artifact instead.
