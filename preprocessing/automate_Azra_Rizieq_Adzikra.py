import pandas as pd

def preprocess(input_path, output_path):
    df = pd.read_csv(input_path)

    # samakan dengan eksperimen
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    df["times_listed"] = (
        df["times_listed"]
        .astype(str)
        .str.replace("K", "000")
        .astype(float)
    )

    df = df.dropna()

    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    preprocess("games.csv", "games_processed.csv")
