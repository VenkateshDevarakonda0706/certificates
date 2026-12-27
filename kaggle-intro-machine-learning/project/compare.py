"""Compare Iowa house price models on one fixed validation split."""
import sys
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

FEATURES = ["LotArea", "YearBuilt", "1stFlrSF", "2ndFlrSF",
            "FullBath", "BedroomAbvGr", "TotRmsAbvGrd"]


def main(folder):
    data = pd.read_csv(folder / "train.csv")
    test = pd.read_csv(folder / "test.csv")
    X, y = data[FEATURES], data["SalePrice"]
    train_X, val_X, train_y, val_y = train_test_split(X, y, random_state=1)
    models = {"Unrestricted tree": DecisionTreeRegressor(random_state=1)}
    for size in [5, 25, 50, 100, 250, 500]:
        models[f"Tree, limit {size}"] = DecisionTreeRegressor(
            max_leaf_nodes=size, random_state=1)
    models["Random forest"] = RandomForestRegressor(n_estimators=100, random_state=1)
    scores = {}
    baseline = mean_absolute_error(val_y, [train_y.median()] * len(val_y))
    print(f"Median baseline MAE  ${baseline:,.2f}")
    for name, model in models.items():
        model.fit(train_X, train_y)
        scores[name] = mean_absolute_error(val_y, model.predict(val_X))
        print(f"{name:24} ${scores[name]:,.2f}")
    best = min(scores, key=scores.get)
    print("Selected model", best)
    final = models[best].fit(X, y)
    output = pd.DataFrame({"Id": test.Id, "SalePrice": final.predict(test[FEATURES])})
    if output.isna().any().any() or not output.Id.is_unique:
        raise ValueError("Check missing predictions or duplicate test IDs")
    output.to_csv("submission.csv", index=False)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
