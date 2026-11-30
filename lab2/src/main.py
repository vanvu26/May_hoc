import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

from utils import IQRClipper, add_features, new_scenario

DATA = "data/advertising_sales.csv"
OUT = "outputs"
MODEL_DIR = "models"
RANDOM_STATE = 42


def prepare_data():
    df = pd.read_csv(DATA)
    cols = ["TV", "Radio", "Newspaper", "Sales"]
    df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=["Sales"]).reset_index(drop=True)
    df[["TV", "Radio", "Newspaper"]] = df[["TV", "Radio", "Newspaper"]].mask(
        df[["TV", "Radio", "Newspaper"]] < 0
    )
    df = add_features(df)

    features = [c for c in df.columns if c != "Sales"]
    X, y = df[features], df["Sales"]
    return df, *train_test_split(X, y, test_size=.2, random_state=RANDOM_STATE), features


def make_model(model):
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("outlier", IQRClipper()),
        ("scaler", StandardScaler()),
        ("model", model)
    ])


def metrics(y, pred):
    mse = mean_squared_error(y, pred)
    return {
        "MAE": mean_absolute_error(y, pred),
        "MSE": mse,
        "RMSE": np.sqrt(mse),
        "R2": r2_score(y, pred)
    }


def compare_models(X_train, X_test, y_train, y_test):
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_STATE),
        "Random Forest": RandomForestRegressor(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(random_state=RANDOM_STATE)
    }
    fitted, rows = {}, []
    for name, model in models.items():
        model = make_model(model).fit(X_train, y_train)
        fitted[name] = model
        rows.append({"Model": name, **metrics(y_test, model.predict(X_test))})
    return pd.DataFrame(rows).sort_values("RMSE").reset_index(drop=True), fitted


def tune_models(X_train, y_train):
    searches = {
        "Tuned Random Forest": (
            make_model(RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1)),
            {"model__n_estimators": [100, 200], "model__max_depth": [None, 5], "model__min_samples_split": [2, 5]}
        ),
        "Tuned Gradient Boosting": (
            make_model(GradientBoostingRegressor(random_state=RANDOM_STATE)),
            {"model__n_estimators": [100, 200], "model__learning_rate": [.05, .1], "model__max_depth": [2, 3]}
        )
    }
    results = {}
    for name, (model, params) in searches.items():
        grid = GridSearchCV(model, params, cv=3, scoring="neg_root_mean_squared_error", n_jobs=1)
        grid.fit(X_train, y_train)
        results[name] = grid
    return results


def final_evaluation(grids, X_test, y_test):
    rows, predictions = [], {}
    for name, grid in grids.items():
        pred = grid.best_estimator_.predict(X_test)
        predictions[name] = pred
        rows.append({"Model": name, **metrics(y_test, pred)})
    result = pd.DataFrame(rows).sort_values("RMSE").reset_index(drop=True)
    best_name = result.iloc[0]["Model"]
    return result, best_name, predictions[best_name]


def save_results(model, model_name, X_test, y_test, pred, features):
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Actual vs Predicted
    plt.figure(figsize=(7, 5))
    plt.scatter(y_test, pred, alpha=.75, edgecolors="black")
    lo, hi = min(y_test.min(), pred.min()), max(y_test.max(), pred.max())
    plt.plot([lo, hi], [lo, hi], "r--")
    plt.xlabel("Actual Sales"); plt.ylabel("Predicted Sales")
    plt.title(f"Actual vs Predicted - {model_name}")
    plt.tight_layout(); plt.savefig(f"{OUT}/sales_prediction_actual_vs_pred.png", dpi=300); plt.close()

    # Residuals
    residuals = y_test - pred
    plt.figure(figsize=(7, 5))
    plt.scatter(pred, residuals, alpha=.75, edgecolors="black")
    plt.axhline(0, color="red", linestyle="--")
    plt.xlabel("Predicted Sales"); plt.ylabel("Residuals")
    plt.title("Residual Analysis")
    plt.tight_layout(); plt.savefig(f"{OUT}/residual_plot.png", dpi=300); plt.close()

    # Feature importance nếu model hỗ trợ
    reg = model.named_steps["model"]
    if hasattr(reg, "feature_importances_"):
        imp = pd.DataFrame({"Feature": features, "Importance": reg.feature_importances_}).sort_values("Importance", ascending=False)
        imp.to_csv(f"{OUT}/feature_importance.csv", index=False)
        plt.figure(figsize=(8, 5)); top = imp.head(10).sort_values("Importance")
        plt.barh(top.Feature, top.Importance)
        plt.xlabel("Importance"); plt.ylabel("Feature"); plt.title("Top Feature Importance")
        plt.tight_layout(); plt.savefig(f"{OUT}/feature_importance.png", dpi=300); plt.close()

    joblib.dump(model, f"{MODEL_DIR}/sales_model.pkl")


if __name__ == "__main__":
    # 1. Data Preparation + Feature Engineering + Train/Test Split
    df, X_train, X_test, y_train, y_test, features = prepare_data()
    print(f"Dataset: {len(df)} rows | Features: {len(features)}")
    print("Missing values:\n", df[["TV", "Radio", "Newspaper", "Sales"]].isnull().sum())

    # 2. Model Selection: compare regression models
    comparison, fitted = compare_models(X_train, X_test, y_train, y_test)
    print("\n--- MODEL COMPARISON ---\n", comparison.to_string(index=False))
    os.makedirs(OUT, exist_ok=True)
    comparison.to_csv(f"{OUT}/model_comparison.csv", index=False)

    # 3. Hyperparameter Tuning
    grids = tune_models(X_train, y_train)
    pd.DataFrame([{"Model": n, "Best Parameters": str(g.best_params_)} for n, g in grids.items()]).to_csv(
        f"{OUT}/best_parameters.csv", index=False
    )
    for name, grid in grids.items():
        print(name, ":", grid.best_params_)

    # 4. Final Evaluation + choose best model
    final, best_name, best_pred = final_evaluation(grids, X_test, y_test)
    print("\n--- FINAL EVALUATION ---\n", final.to_string(index=False))
    print("Selected model:", best_name)
    final.to_csv(f"{OUT}/final_model_evaluation.csv", index=False)
    save_results(grids[best_name].best_estimator_, best_name, X_test, y_test, best_pred, features)

    # 5. Deployment: predict a new scenario
    scenario = new_scenario(200, 30, 20)
    prediction = grids[best_name].best_estimator_.predict(scenario)[0]
    print(f"\nNew scenario: TV=200, Radio=30, Newspaper=20")
    print(f"Predicted Sales: {prediction:.2f}")
