import os
import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib

try:
    import torch  # type: ignore[import-not-found]
    from torch import nn  # type: ignore[import-not-found]
except ImportError as exc:
    raise RuntimeError(
        "PyTorch is required to run this script. Install it with: pip install torch"
    ) from exc

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# Lab 4 - MLP Regression implemented with PyTorch.
# Main dataset: boston_data.csv (404 rows, 13 features + medv target).
# Optional Kaggle test file: boston_test_data.csv (102 rows, no target).

RANDOM_STATE = 42
EPOCHS = 100
LEARNING_RATE = 0.001
TEST_SIZE = 0.20
BATCH_SIZE = 32
TARGET_COLUMN = "medv"

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
OUTPUT_DIR = ROOT / "output"
MODEL_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

LOCAL_DATA = ROOT / "data" / "boston_data.csv"
LOCAL_KAGGLE_TEST = ROOT / "data" / "boston_test_data.csv"


class MLPRegressor(nn.Module):
    def __init__(self, input_size):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1),
        )

    def forward(self, x):
        return self.network(x)


def resolve_training_data():
    """Find boston_data.csv locally or anywhere under /kaggle/input."""
    candidates = [
        Path(os.getenv("DATA_PATH", "")),
        LOCAL_DATA,
        Path("/kaggle/input/boston-dataset/boston_data.csv"),
        Path("/kaggle/input/boston-housing-dataset/boston_data.csv"),
    ]
    for path in candidates:
        if str(path) and path.exists() and path.is_file():
            return path

    kaggle_root = Path("/kaggle/input")
    if kaggle_root.exists():
        matches = list(kaggle_root.rglob("boston_data.csv"))
        if matches:
            return matches[0]

    raise FileNotFoundError(
        "Không tìm thấy boston_data.csv. Hãy đặt file trong data/ "
        "hoặc đặt DATA_PATH trỏ tới file trên Kaggle."
    )


def validate_data(df):
    required = {"crim", "zn", "indus", "chas", "nox", "rm", "age",
                "dis", "rad", "tax", "ptratio", "black", "lstat", TARGET_COLUMN}
    missing_cols = required - set(df.columns)
    if missing_cols:
        raise ValueError(f"Thiếu cột bắt buộc: {sorted(missing_cols)}")
    if df.empty:
        raise ValueError("Dataset đang rỗng.")
    if df.isnull().sum().sum() != 0:
        raise ValueError("Dataset còn giá trị thiếu.")
    if len(df) != 404:
        print(f"Cảnh báo: dataset có {len(df)} dòng; file Kaggle cung cấp có 404 dòng.")


def main():
    np.random.seed(RANDOM_STATE)
    torch.manual_seed(RANDOM_STATE)

    data_path = resolve_training_data()
    df = pd.read_csv(data_path)
    df.columns = [str(c).strip().lower() for c in df.columns]
    validate_data(df)

    feature_columns = [c for c in df.columns if c != TARGET_COLUMN]
    X = df[feature_columns].apply(pd.to_numeric, errors="raise")
    y = pd.to_numeric(df[TARGET_COLUMN], errors="raise")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    target_scaler = StandardScaler()
    y_train_scaled = target_scaler.fit_transform(y_train.to_numpy().reshape(-1, 1)).ravel()
    y_test_scaled = target_scaler.transform(y_test.to_numpy().reshape(-1, 1)).ravel()
    joblib.dump(scaler, MODEL_DIR / "scaler.joblib")
    joblib.dump(target_scaler, MODEL_DIR / "target_scaler.joblib")

    # ==================== MLP PyTorch ====================
    model = MLPRegressor(X_train_scaled.shape[1])
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)

    Xtr = torch.tensor(X_train_scaled, dtype=torch.float32)
    ytr = torch.tensor(y_train_scaled, dtype=torch.float32).view(-1, 1)
    Xte = torch.tensor(X_test_scaled, dtype=torch.float32)
    yte = torch.tensor(y_test_scaled, dtype=torch.float32).view(-1, 1)

    train_losses, test_losses = [], []

    # Full-batch training is intentional here for a small 404-row dataset.
    for epoch in range(EPOCHS):
        model.train()
        optimizer.zero_grad()
        pred = model(Xtr)
        loss = criterion(pred, ytr)
        loss.backward()
        optimizer.step()

        model.eval()
        with torch.no_grad():
            test_pred_tensor = model(Xte)
            test_loss = criterion(test_pred_tensor, yte)

        train_losses.append(float(loss.item()))
        test_losses.append(float(test_loss.item()))

    model.eval()
    with torch.no_grad():
        y_pred_mlp_scaled = model(Xte).numpy().ravel()
    y_pred_mlp = target_scaler.inverse_transform(y_pred_mlp_scaled.reshape(-1, 1)).ravel()

    torch.save(
        {
            "model_state_dict": model.state_dict(),
            "input_size": X_train_scaled.shape[1],
            "target_column": TARGET_COLUMN,
            "feature_columns": feature_columns,
            "target_scaling": "StandardScaler",
        },
        MODEL_DIR / "mlp_regressor.pth",
    )

    # ==================== Baseline regression models ====================
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree Regression": DecisionTreeRegressor(random_state=RANDOM_STATE),
        "Random Forest Regression": RandomForestRegressor(
            n_estimators=100, random_state=RANDOM_STATE
        ),
    }

    predictions = pd.DataFrame({
        "y_actual": y_test.to_numpy(),
        "MLP_PyTorch": y_pred_mlp,
    }, index=y_test.index)

    results = [{
        "Model": "MLP PyTorch",
        "MSE": mean_squared_error(y_test, y_pred_mlp),
        "MAE": mean_absolute_error(y_test, y_pred_mlp),
        "R2": r2_score(y_test, y_pred_mlp),
    }]

    model_files = {
        "Linear Regression": "linear_regression.joblib",
        "Decision Tree Regression": "decision_tree.joblib",
        "Random Forest Regression": "random_forest.joblib",
    }

    for name, reg in models.items():
        reg.fit(X_train_scaled, y_train)
        pred = reg.predict(X_test_scaled)
        predictions[name] = pred
        results.append({
            "Model": name,
            "MSE": mean_squared_error(y_test, pred),
            "MAE": mean_absolute_error(y_test, pred),
            "R2": r2_score(y_test, pred),
        })
        joblib.dump(reg, MODEL_DIR / model_files[name])

    result_df = pd.DataFrame(results).sort_values("MSE")
    result_df.to_csv(OUTPUT_DIR / "metrics.csv", index=False, encoding="utf-8-sig")
    predictions.sort_index().to_csv(
        OUTPUT_DIR / "predictions.csv", index=False, encoding="utf-8-sig"
    )

    # Optional unlabeled Kaggle test prediction. No MSE/R2 is calculated because medv is absent.
    kaggle_test_path = LOCAL_KAGGLE_TEST
    if not kaggle_test_path.exists():
        kaggle_root = Path("/kaggle/input")
        matches = list(kaggle_root.rglob("boston_test_data.csv")) if kaggle_root.exists() else []
        kaggle_test_path = matches[0] if matches else None
    if kaggle_test_path:
        ext = pd.read_csv(kaggle_test_path)
        ext.columns = [str(c).strip().lower() for c in ext.columns]
        if set(feature_columns).issubset(ext.columns) and TARGET_COLUMN not in ext.columns:
            ext_x = ext[feature_columns].apply(pd.to_numeric, errors="raise")
            ext_scaled = scaler.transform(ext_x)
            ext_tensor = torch.tensor(ext_scaled, dtype=torch.float32)
            with torch.no_grad():
                ext_scaled_pred = model(ext_tensor).numpy().ravel()
            ext_pred = target_scaler.inverse_transform(ext_scaled_pred.reshape(-1, 1)).ravel()
            pd.DataFrame({"MLP_PyTorch_prediction": ext_pred}).to_csv(
                OUTPUT_DIR / "kaggle_test_predictions.csv", index=False, encoding="utf-8-sig"
            )

    metadata = {
        "dataset_file": str(data_path),
        "dataset_shape": list(df.shape),
        "feature_columns": feature_columns,
        "target_column": TARGET_COLUMN,
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
        "random_state": RANDOM_STATE,
        "epochs": EPOCHS,
        "batch_size": BATCH_SIZE,
        "learning_rate": LEARNING_RATE,
        "target_scaling": "StandardScaler",
        "test_size_ratio": TEST_SIZE,
        "framework": "PyTorch",
    }
    (OUTPUT_DIR / "run_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # ==================== Figures ====================
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, EPOCHS + 1), train_losses, label="Train MSE")
    plt.plot(range(1, EPOCHS + 1), test_losses, label="Test MSE")
    plt.xlabel("Epoch")
    plt.ylabel("MSE")
    plt.title("PyTorch MLP Training Curve")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "training_curve.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.scatter(y_test, y_pred_mlp)
    low = min(float(y_test.min()), float(y_pred_mlp.min()))
    high = max(float(y_test.max()), float(y_pred_mlp.max()))
    plt.plot([low, high], [low, high], linestyle="--")
    plt.xlabel("Actual Price (MEDV)")
    plt.ylabel("Predicted Price")
    plt.title("Actual vs Predicted - PyTorch MLP")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "actual_vs_predicted_mlp.png", dpi=150)
    plt.close()

    print(f"Dataset: {data_path}")
    print(f"Shape: {df.shape}")
    print(f"Train/Test: {len(X_train)}/{len(X_test)}")
    print("\nMODEL COMPARISON")
    print(result_df.to_string(index=False))
    print("\nSaved to models/ and output/.")


if __name__ == "__main__":
    main()
