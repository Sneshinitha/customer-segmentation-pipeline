import pandas as pd, numpy as np, pickle, os
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

FEATURES = ["total_purchases", "total_spent", "page_views", "clicks", "discounts_used", "days_active"]
SEGMENT_NAMES = {0: "High-Value Loyalists", 1: "Bargain Hunters", 2: "Window Shoppers", 3: "Occasional Buyers"}

def train_model():
  df = pd.read_csv("data/customers.csv")
  X = df[FEATURES].values
  scaler = StandardScaler()  # brings all numbers to same scale
  X_scaled = scaler.fit_transform(X)
  kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
  labels = kmeans.fit_predict(X_scaled)
  print(f"Silhouette Score: {silhouette_score(X_scaled, labels):.3f}")
  os.makedirs("models", exist_ok=True)
  pickle.dump(kmeans, open("models/kmeans.pkl", "wb"))
  pickle.dump(scaler, open("models/scaler.pkl", "wb"))
  df["segment_id"] = labels
  df["segment_name"] = df["segment_id"].map(SEGMENT_NAMES)
  df.to_csv("data/customers_segmented.csv", index=False)
  print(df.groupby("segment_name")[FEATURES].mean().round(1))

def predict_segment(customer):
  kmeans = pickle.load(open("models/kmeans.pkl", "rb"))
  scaler = pickle.load(open("models/scaler.pkl", "rb"))
  X = np.array([[customer[f] for f in FEATURES]])
  label = int(kmeans.predict(scaler.transform(X))[0])
  return {"segment_id": label, "segment_name": SEGMENT_NAMES.get(label, f"Segment {label}")}

def get_cluster_summary():
  df = pd.read_csv("data/customers_segmented.csv")
  return df.groupby(["segment_id","segment_name"])[FEATURES].mean().round(2).reset_index().to_dict(orient="records")

if __name__ == "__main__": train_model()