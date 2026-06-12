import joblib
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "predict_freight_model.pkl"


# def load_model(model_path: str = MODEL_PATH):
#     """
#     Load trained freight cost prediction model.
#     """

#     with open(str(model_path), "rb") as f:
#         model = joblib.load(f)

#     return model
def load_model(model_path=MODEL_PATH):
    try:
        with open(model_path, "rb") as f:
            model = joblib.load(f)
        return model
    except Exception as e:
        print(type(e))
        print(e)
        raise


def predict_freight_cost(input_data):
    """
    Predict freight cost for new vendor invoices.

    Parameters
    ----------
    input_data : dict

    Returns
    -------
    pd.DataFrame with predicted freight cost
    """

    model = load_model()

    input_df = pd.DataFrame(input_data)

    input_df["Predicted_Freight"] = (
        model.predict(input_df).round()
    )

    return input_df


if __name__ == "__main__":

    # Example inference run (local testing)
    sample_data = {
        "Dollars": [18500, 9000, 3000, 200]
    }

    prediction = predict_freight_cost(sample_data)

    print(prediction)