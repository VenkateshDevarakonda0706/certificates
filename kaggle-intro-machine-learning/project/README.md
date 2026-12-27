# Iowa house price prediction

Use the [course competition data](https://www.kaggle.com/competitions/home-data-for-ml-course/data). Keep train.csv and test.csv together outside the repository. From this directory in Windows CMD, run the following commands with the path to that folder.

```cmd
python -m pip install -r requirements.txt
python compare.py "C:\path\to\data"
```

The script compares a training median, an unrestricted tree, six leaf limits and a random forest on one fixed split. It selects the lowest validation MAE among trainable models and refits that configuration on all labeled rows. The printed scores guide model selection and may be optimistic after tuning.

The generated submission.csv contains one prediction per test Id. The script does not send it to Kaggle. The practice notebook runs separately in Kaggle with the course dataset attached.
