from pathlib import Path

from mortgage_default_risk import loader
from mortgage_default_risk.features import COLUMNS, KEEP_COLUMNS
from mortgage_default_risk.loader import find_file, read_sample


def test_col():
    assert len(COLUMNS) == 114, f"expected 114 columns but got {len(COLUMNS)}"
    assert len(COLUMNS) == len(set(COLUMNS)), "not a unique list."

    assert len(KEEP_COLUMNS) == 57, f"expected 57 columns but got {len(KEEP_COLUMNS)}"
    for column in KEEP_COLUMNS:
        assert column in COLUMNS, f"{column} is not found in COLUMNS" 

TESTS_DIR =  Path(__file__).resolve().parent
def test_find_read_sample(monkeypatch):
    monkeypatch.setattr(loader,"RAW_DIR",TESTS_DIR)

    a = find_file("2022Q1")
    assert a.exists(), "wrong file returned."

    read = read_sample("2022Q1",50)
    assert read.shape == (50,114)
    assert read['loan_id'].iloc[0].startswith("0")

