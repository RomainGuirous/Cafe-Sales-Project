import pandas as pd
import os

def chargement_csv_to_df_pandas(csv, path) -> pd.DataFrame | None:
    """
    Charge un fichier CSV dans un DataFrame pandas.
    
    Args:
        csv (str): Le nom du fichier CSV.
        path (str): Le chemin vers le répertoire contenant le fichier CSV.
        
    Returns:
        pd.DataFrame: Le DataFrame contenant les données du CSV.
    
    Raises:
        FileNotFoundError: Si le fichier n'est pas trouvé.
        pd.errors.EmptyDataError: Si le fichier est vide.
    """
    try:
        df = pd.read_csv(os.path.join(path, csv), encoding="utf-8")
        return df
    except FileNotFoundError:
        raise FileNotFoundError("Erreur : le fichier n'a pas été trouvé.")
    except pd.errors.EmptyDataError:
        raise pd.errors.EmptyDataError("Erreur : le fichier est vide.")

if __name__ == "__main__":
    path = "data/raw"
    csv = "dirty_cafe_sales.csv"
    df = chargement_csv_to_df_pandas(csv,path)
    print(f"nb de lignes / colonnes : {df.shape}")
    print(f"types de colonnes + valeurs manquantes: {df.info()}")
    print(f"premières lignes: {df.head()}")