import pytest
import pandas as pd
from src.data_loader import chargement_csv_to_df_pandas

def test_chargement_csv_to_df_pandas_ok():
    df = chargement_csv_to_df_pandas("basique.csv","tests/data_tests")
    assert not df.empty
    assert isinstance(df, pd.DataFrame)

def test_chargement_csv_empty_raises():
    with pytest.raises(pd.errors.EmptyDataError, match="Erreur : le fichier est vide."):
        chargement_csv_to_df_pandas("empty.csv", "tests/data_tests")

def test_chargement_csv_absent_raises():
    with pytest.raises(FileNotFoundError, match="Erreur : le fichier n'a pas été trouvé."):
        chargement_csv_to_df_pandas("not_here.csv", "tests/data_tests")