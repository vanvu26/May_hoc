import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class IQRClipper(BaseEstimator, TransformerMixin):
    """Giới hạn outlier bằng IQR, chỉ học ngưỡng từ training data."""

    def fit(self, X, y=None):
        X = pd.DataFrame(X)
        self.columns_ = X.columns
        q1, q3 = X.quantile(.25), X.quantile(.75)
        iqr = q3 - q1
        self.lower_ = q1 - 1.5 * iqr
        self.upper_ = q3 + 1.5 * iqr
        return self

    def transform(self, X):
        X = pd.DataFrame(X, columns=self.columns_)
        return X.clip(self.lower_, self.upper_, axis="columns").values


def add_features(df):
    """Feature engineering cho TV, Radio, Newspaper."""
    df = df.copy()
    total = df[["TV", "Radio", "Newspaper"]].sum(axis=1, min_count=1)
    df["Total_Ad_Spend"] = total
    df["TV_Radio_Interaction"] = df.TV * df.Radio
    df["TV_Newspaper_Interaction"] = df.TV * df.Newspaper
    df["Radio_Newspaper_Interaction"] = df.Radio * df.Newspaper
    total = total.replace(0, np.nan)
    df["TV_Share"] = df.TV / total
    df["Radio_Share"] = df.Radio / total
    df["Newspaper_Share"] = df.Newspaper / total
    return df


def new_scenario(TV, Radio, Newspaper):
    return add_features(pd.DataFrame({
        "TV": [TV], "Radio": [Radio], "Newspaper": [Newspaper]
    })).drop(columns="Sales", errors="ignore")
