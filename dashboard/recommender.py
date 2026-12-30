import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

scorecard = pd.read_csv(
    BASE_DIR / "data" / "processed" / "fund_scorecard.csv"
)

fund_master = pd.read_csv(
    BASE_DIR / "data" / "processed" / "clean_fund_master.csv"
)

recommender_data = pd.merge(
    scorecard,
    fund_master[["amfi_code", "risk_category"]],
    on="amfi_code",
    how="inner"
)

def recommend_funds(risk_appetite):

    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Low", "Moderate"],
        "High": ["High", "Very high"]
    }

    if risk_appetite not in risk_mapping:
        raise ValueError("Choose Low, Moderate, or High.")

    recommendations = recommender_data[
        recommender_data["risk_category"].isin(
            risk_mapping[risk_appetite]
        )
    ].copy()

    recommendations = recommendations.sort_values(
        "Fund_Score", ascending=False
    ).head(3)

    return recommendations[
        ["amfi_code", "risk_category",
         "CAGR_3Y", "Sharpe_Ratio", "Fund_Score"]
    ]


if __name__ == "__main__":
    for appetite in ["Low", "Moderate", "High"]:
        print(f"\nTop 3 funds for {appetite} risk appetite:")
        print(recommend_funds(appetite).to_string(index=False))