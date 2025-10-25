import pandas as pd
from data_cleaner import prepare_data
from model_trainer import train_model
from predictor import predict_winner

def main():
    print("🏀 NBA Winner Prediction Project Starting (Local CSV Mode)...\n")

    # ✅ Step 1: Load local data (CSV file)
    csv_file = "database_24_25.csv"  # Adjust the name if different
    df = pd.read_csv(csv_file)
    print(f"✅ Data loaded from {csv_file}")
    print(df.head())

    # ✅ Step 2: Prepare data
    X, y, df_clean = prepare_data(df)

    # ✅ Step 3: Train model
    model = train_model(X, y)

    # ✅ Step 4: Predict winner
    predict_winner(df, model)


if __name__ == "__main__":
    main()
