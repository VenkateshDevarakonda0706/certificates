# Learning notes

| Lesson | What I practiced | What I check |
|---|---|---|
| 1. How models work | Follow a house through a sequence of yes/no questions. A regression tree with squared error predicts the mean price in the final group. | How many examples support each prediction? |
| 2. Basic data exploration | Inspect rows, dimensions, types and missing values with pandas. | A column's count excludes missing entries. Check the features I use before dropping rows. |
| 3. First model | Select seven columns for X and SalePrice for y. Call fit, then predict. | Keep the sale price out of the input features. |
| 4. Validation | Reserve 365 houses and compute mean absolute error in dollars. | Compare actual and predicted prices for the same houses in the same order. |
| 5. Tree size | Compare leaf limits of 5, 25, 50, 100, 250 and 500. | High errors on both sets can signal underfitting. A widening gap can signal overfitting. |
| 6. Random forests | Average predictions from trees trained on bootstrap samples. | Check that the mean of the individual estimates matches the forest prediction. |
| 7. Competitions | Refit the selected model and predict prices for test rows. | Keep each Id paired with its prediction. Export only Id and SalePrice. |

## Interview review

**Why use absolute errors?** A $10,000 overestimate and a $10,000 underestimate average to zero as signed errors. Their MAE is $10,000.

**Why use a median baseline?** The median training price minimizes absolute error among constant predictions on the training set. A useful model should improve on that simple reference on unseen homes.

**When can I refit on all rows?** After choosing a configuration. Once the validation rows are part of training, a fresh test set is needed for an independent score.
