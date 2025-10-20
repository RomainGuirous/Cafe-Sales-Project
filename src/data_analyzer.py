import pandas as pd

def chiffre_d_affaire_total(df: pd.DataFrame) -> float:
    """
    Calcule le chiffre d'affaires total à partir de la colonne 'Total Spent'.
    
    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.
        
    Returns:
        float: Le chiffre d'affaires total.
    """
    return df["Total Spent"].sum()

def ventes_par_categorie_de_produit(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule les ventes (CA) par catégorie de produit.
    
    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.
        
    Returns:
        pd.DataFrame: DataFrame avec les ventes par catégorie.
    """
    df_copy = df.copy()
    #.reset_index() => pour transformer série en df
    df_result = df_copy.groupby("Categorie")["Total Spent"].sum().reset_index()
    
    return df_result

def ventes_par_jour(df: pd.DataFrame) -> pd.DataFrame:
    """"
    Calcule les ventes (CA) par jour.
    
    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.
        
    Returns:
        pd.DataFrame: DataFrame avec les ventes par jour.
    """
    df_result = df.groupby("Transaction Date")["Total Spent"].sum().reset_index()
    df_result.columns = ['Transaction Date', 'Total Spent']
    
    return df_result

def ventes_par_mois(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule les ventes (CA) par mois.

    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.

    Returns:
        pd.DataFrame: DataFrame avec les ventes par mois.
    """
    df_result = df.groupby(df['Transaction Date'].dt.strftime('%Y-%m'))['Total Spent'].sum().reset_index()
    df_result.columns = ['annee_mois', 'Total Spent']

    return df_result

def ventes_par_an(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule les ventes (CA) par année.
    
    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.
        
    Returns:
        pd.DataFrame: DataFrame avec les ventes par année.
    """
    df_result = df.groupby(df['Transaction Date'].dt.strftime('%Y'))['Total Spent'].sum().reset_index()
    df_result.columns = ['annee', 'Total Spent']
    
    return df_result

def top_10_vente(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule les ventes (CA) par année.
    
    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.
        
    Returns:
        pd.DataFrame: DataFrame avec les ventes par année.
    """
    df_result = df.groupby('Item')['Total Spent'].sum().reset_index()
    df_result = df_result.sort_values('Total Spent', ascending=False)

    return df_result.head(10)

def ticket_moyen(df: pd.DataFrame) -> float:
    """
    Calcule le ticket moyen (CA moyen par transaction).

    Args:
        df (pd.DataFrame): Le DataFrame contenant les données de vente.

    Returns:
        float: Le ticket moyen.
    """
    df_ventes_total = chiffre_d_affaire_total(df)
    nbr_ligne = len(df)
    if len(df) > 0:
        return df_ventes_total/nbr_ligne
    else:
        return 0
    
def statistiques_descriptives(df: pd.DataFrame, col: str) -> dict:
    """
    Retourne la moyenne, médiane et écart-type d'une colonne numérique.

    Args:
        df (pd.DataFrame): Le DataFrame contenant les données.
        col (str): Le nom de la colonne à analyser.

    Returns:
        dict: Un dictionnaire contenant la moyenne, la médiane et l'écart-type.
    
    Raises:
        ValueError: Si la colonne n'est pas numérique ou est vide.
    """
    if df.empty:
        raise ValueError("Le DataFrame est vide")
    
    if col not in df.columns:
        raise ValueError(f"La colonne '{col}' n'existe pas")
    
    if df[col].dtype not in ['int64', 'float64']:
        raise ValueError(f"La colonne '{col}' n'est pas numérique")
    
    return {
        "moyenne": df[col].mean(),
        "mediane": df[col].median(),
        "ecart_type": df[col].std()
    }
