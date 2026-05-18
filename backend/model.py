import os
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from scipy.stats import chi2_contingency

def run_ml():

    path = os.path.join(os.path.dirname(__file__), "dataset.csv")
    data = pd.read_csv(path)

    # -------- Features --------
    X = data[['Age']]
    y = data['Influenced']

    # -------- Logistic Regression --------
    log_model = LogisticRegression()
    log_model.fit(X, y)
    log_pred = log_model.predict(X)

    # -------- Random Forest --------
    rf_model = RandomForestClassifier()
    rf_model.fit(X, y)
    rf_pred = rf_model.predict(X)

    # -------- Accuracy --------
    log_acc = round(accuracy_score(y, log_pred) * 100, 2)
    rf_acc = round(accuracy_score(y, rf_pred) * 100, 2)

    # -------- Influence Count --------
    influenced = int(sum(rf_pred))
    not_influenced = int(len(rf_pred) - influenced)

    # -------- Platform Usage --------
    platform_data = data[['Facebook', 'YouTube', 'Instagram']]
    platform_sum = platform_data.sum().tolist()

    # -------- Age Distribution --------
    age_dist = data['AgeGroup'].value_counts().tolist()

    # -------- KMeans Clustering --------
    kmeans = KMeans(n_clusters=3, n_init=10)
    clusters = kmeans.fit_predict(platform_data)
    cluster_counts = pd.Series(clusters).value_counts().tolist()

    # -------- Chi-Square --------
    table = pd.crosstab(data['AgeGroup'], data['Influenced'])
    chi2, p, dof, expected = chi2_contingency(table)

    # -------- Insight --------
    insight = "Users aged 18-25 are more influenced by social media ads"

    # -------- Recommendation --------
    recommendation = "Focus marketing on Instagram & YouTube for better engagement"

    return {
        "influence": [influenced, not_influenced],
        "platform": platform_sum,
        "age": age_dist,
        "clusters": cluster_counts,
        "log_acc": log_acc,
        "rf_acc": rf_acc,
        "chi": round(chi2, 2),
        "insight": insight,
        "recommendation": recommendation
    }