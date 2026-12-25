# Local datasets

Only `movie_titles_metadata.tsv` is currently tracked. The repository already ignored CSV files; this is deliberately preserved. Place your original CSVs here before running the notebooks. Keep any confidential data local. Do not commit new datasets unless their redistribution terms permit it.

| Expected filename | Notebook(s) | Availability |
|---|---|---|
| movie_titles_metadata.tsv | Working with CSV | Included |
| aug_train.csv | Working with CSV | Supply original |
| zomato.csv | Working with CSV | Supply original |
| BX-Books.csv | Working with CSV | Supply original |
| IPL.csv | Working with CSV; IPL EDA | Supply original |
| organizations-100.csv | Organization statistics EDA | Supply original |
| Placement.csv | Placement logistic regression | Supply original |
| Social_Network_Ads.csv | Standard scaling | Supply original |
| cars.csv | One-hot encoding | Supply original |
| covid_toy.csv | ColumnTransformer | Supply original |
| titanic.csv | Manual pipeline training draft (expects PassengerId, Name, Ticket, Cabin, Survived and the seven listed features) | Supply original file; see pipeline guide |
| Titanic-Dataset.csv | Titanic preprocessing; Titanic profiling | Supply original |
| Titanic (Kaggle) | Titanic univariate analysis | Existing notebook downloads [yasserh/titanic-dataset](https://www.kaggle.com/datasets/yasserh/titanic-dataset) |
| Wine quality (Kaggle) | Wine quality loading | Existing notebook downloads [yasserh/wine-quality-dataset](https://www.kaggle.com/datasets/yasserh/wine-quality-dataset) |

The exact historical sources or versions of the missing local files are not recorded. Their filenames are taken from the original notebooks, not invented retrieval links. Check each file's column names before use. Kaggle examples require network access and may require an account.
