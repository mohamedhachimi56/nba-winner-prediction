import pandas as pd
import matplotlib.pyplot as plt

def predict_winner(df_original, model):
    """Predict top performing players based on their stats."""
    print("\n🔮 Predicting Top Players...")

    # Extract numeric data for prediction
    X = df_original[["PTS", "TRB", "AST"]]
    df_original["predicted_performance"] = model.predict(X)

    # Filter top players by prediction
    top_players = df_original[df_original["predicted_performance"] == 1]
    top_players = top_players.sort_values(by="PTS", ascending=False)

    # Display top players
    print("\n🏆 Top Predicted Players:")
    print(top_players[["Player", "Tm", "PTS", "AST", "TRB"]].head(10))

    # --- Plot top 10 players ---
    top10 = top_players.head(10)
    plt.figure(figsize=(10, 6))
    plt.bar(top10["Player"], top10["PTS"], color="royalblue")
    plt.xlabel("Player")
    plt.ylabel("Points (PTS)")
    plt.title("🏀 Top 10 Predicted NBA Players (by Points)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
