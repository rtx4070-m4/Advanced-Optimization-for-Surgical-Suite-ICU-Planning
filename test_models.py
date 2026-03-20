
from src.data_preprocessing import load_data
from src.milp_model import build_model

def test_model():
    df = load_data()
    model, x = build_model(df)
    assert model is not None
