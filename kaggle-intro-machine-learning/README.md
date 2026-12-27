# Intro to Machine Learning

**Venkatesh Devarakonda** · [Kaggle Learn](https://www.kaggle.com/learn/intro-to-machine-learning)

[Certificate of completion](certificate/) · [Learning notes](learning-notes.md) · [Practice notebook](exercises/Iowa-Practice.ipynb) · [House price project](project/README.md)

## How well does a decision tree predict an unseen sale?

I used seven property features to predict sale prices for homes in Iowa. The first five training predictions matched their recorded prices. When I held out 365 houses and trained a new tree on the other 1,095, the average absolute error was **$29,652.93**.

That gap led me to compare tree sizes and try a random forest. The project uses the same validation houses for every candidate so the scores are directly comparable.

| Recorded result | Value |
|---|---:|
| Iowa training file | 1,460 rows and 81 columns |
| Validation split | 25%, random seed 1 |
| Unrestricted decision tree | $29,652.93 validation MAE |

The recorded figures come from my data exploration and validation exercises. The project script recalculates the comparison and produces a submission file. No leaderboard score is claimed.
