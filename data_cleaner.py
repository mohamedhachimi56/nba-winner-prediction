import pandas as pd

def prepare_data(df: pd.DataFrame):
    """Prepare Kaggle player data for model training."""
    print("🧹 Cleaning Kaggle player data...")

    # Use columns that actually exist in your CSV file
    numeric_cols = ["PTS", "TRB", "AST"]  # PTS = points, TRB = total rebounds, AST = assists

    # Select only these columns and drop missing values
    df = df[numeric_cols].dropna()

    # Create a simple target: players who scored > 20 points = 1 (good performance)
    df["winner"] = df["PTS"].apply(lambda x: 1 if x > 20 else 0)

    X = df[["PTS", "TRB", "AST"]]
    y = df["winner"]

    print(f"✅ Data ready. {len(df)} samples.\n")
    return X, y, df
