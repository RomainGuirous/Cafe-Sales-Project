import pandas as pd
from unidecode import unidecode

def suppression_doublons(df):
    return df.drop_duplicates()

def colonnes_avec_na(df: pd.DataFrame) -> list[str]:
    """
    Retourne la liste des colonnes contenant au moins une valeur manquante.

    Args:
        df (pd.DataFrame): Le DataFrame à analyser.

    Returns:
        list[str]: Liste des noms de colonnes avec des valeurs manquantes.
    """
    return df.columns[df.isna().any()].tolist()

def suppression_ligne_si_valeur_manquante(df: pd.DataFrame) -> pd.DataFrame:
    """
    Supprime les lignes contenant au moins une valeur manquante.
    
    Args:
        df (pd.DataFrame): Le DataFrame à nettoyer.
        
    Returns:
        pd.DataFrame: Le DataFrame nettoyé sans lignes avec valeurs manquantes.
    """
    return df.dropna().copy()

def remplacer_valeur(df: pd.DataFrame, valeur_avant, valeur_apres) -> pd.DataFrame:
    """
    Remplace toutes les occurrences d'une valeur spécifique dans le DataFrame par une nouvelle valeur.

    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        valeur_avant: La valeur à remplacer.
        valeur_apres: La nouvelle valeur à utiliser.

    Returns:
        pd.DataFrame: Le DataFrame avec les valeurs remplacées.
    """
    if valeur_avant is None:
        # Utiliser fillna() pour remplacer les valeurs NaN/None
        return df.fillna(valeur_apres)
    else:
        # Utiliser replace() pour les autres valeurs
        return df.replace(valeur_avant, valeur_apres)
    
def imputer_valeurs_manquantes(df: pd.DataFrame, column: str, strategy: str = 'valeur', valeur_defaut=None) -> pd.DataFrame:
    """
    Impute les valeurs manquantes d'une colonne selon différentes stratégies.

    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        column (str): Le nom de la colonne à traiter.
        strategy (str): La stratégie d'imputation ('valeur', 'moyenne', 'mediane', 'mode').
        valeur_defaut: La valeur par défaut si strategy='valeur'.

    Returns:
        pd.DataFrame: Le DataFrame avec les valeurs imputées.
    """
    df_copy = df.copy()
    
    if strategy == 'valeur':
        df_copy[column] = df_copy[column].fillna(valeur_defaut)
    elif strategy == 'moyenne':
        if df_copy[column].dtype in ['int64', 'float64']:
            df_copy[column] = df_copy[column].fillna(df_copy[column].mean())
        else:
            raise ValueError(f"La stratégie 'moyenne' ne peut être appliquée qu'aux colonnes numériques. Colonne '{column}' est de type {df_copy[column].dtype}")
    elif strategy == 'mediane':
        if df_copy[column].dtype in ['int64', 'float64']:
            df_copy[column] = df_copy[column].fillna(df_copy[column].median())
        else:
            raise ValueError(f"La stratégie 'médiane' ne peut être appliquée qu'aux colonnes numériques. Colonne '{column}' est de type {df_copy[column].dtype}")
    elif strategy == 'mode':
        mode_value = df_copy[column].mode()
        if not mode_value.empty:
            df_copy[column] = df_copy[column].fillna(mode_value[0])
    else:
        raise ValueError(f"Stratégie '{strategy}' non reconnue. Utilisez 'valeur', 'moyenne', 'mediane' ou 'mode'.")
    
    return df_copy

def standardiser_dates(df: pd.DataFrame, column: str="Transaction Date") -> pd.DataFrame:
    """
    Convertit une colonne de dates vers le format ISO 8601 (YYYY-MM-DD).
    
    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        column (str): Le nom de la colonne contenant les dates.
        
    Returns:
        pd.DataFrame: Le DataFrame avec les dates standardisées au format string ISO.
    """
    df_copy = df.copy()
    
    # Normaliser les séparateurs : remplacer "." et "-" par "/"
    df_copy[column] = df_copy[column].astype(str).str.replace(r'[.-]', '/', regex=True)
    
    # Convertir vers datetime avec gestion automatique des formats
    datetime_series = pd.to_datetime(
        df_copy[column], 
        errors='coerce'  # Remplace les dates invalides par NaT
    )
    
    # Convertir au format ISO 8601, en gardant NaT comme None
    df_copy[column] = datetime_series.dt.strftime('%Y-%m-%d')
    df_copy[column] = df_copy[column].where(datetime_series.notna(), None)
    
    return df_copy

def verif_prix_positif(df : pd.DataFrame, col: str, option: str) -> pd.DataFrame:
    df_copy = df.copy()
    """
    Vérifie que les valeurs dans une colonne de prix sont positives.
    Si une valeur est négative, elle est remplacée selon l'option choisie.
    
    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        col (str): Le nom de la colonne contenant les prix.
        option (str): L'option de remplacement ('zero' pour remplacer par 0, 'abs' pour prendre la valeur absolue).
        
    Returns:
        pd.DataFrame: Le DataFrame avec les prix vérifiés.
    """
    if option == "zero":
        df_copy[col] = df_copy[col].where(df_copy[col] >= 0, 0)
    elif option == "abs":
        df_copy[col] = df_copy[col].where(df_copy[col] >= 0, df_copy[col].abs())

    return df_copy

def uniformiser_prix(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """
    Arrondit les valeurs d'une colonne de prix à deux décimales.
    
    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        col (str): Le nom de la colonne contenant les prix.
        
    Returns:
        pd.DataFrame: Le DataFrame avec les prix arrondis.
    """
    df_copy = df.copy()
    df_copy[col] = df_copy[col].replace(r',', '.', regex=True)
    df_copy[col] = df_copy[col].astype(float).round(2)
    return df_copy

def valeurs_aberrantes(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """
    Identifie les valeurs aberrantes dans une colonne en utilisant la méthode IQR.
    
    Args:
        df (pd.DataFrame): Le DataFrame à analyser.
        col (str): Le nom de la colonne à analyser.
        
    Returns:
        pd.DataFrame: Le DataFrame avec une colonne 'is_outlier' ajoutée.
    """
    df_copy = df.copy()

    Q1 = df_copy[col].quantile(0.25)
    Q3 = df_copy[col].quantile(0.75)
    IQR = Q3 - Q1
    # Valeur aberrante si < Q1 - 1.5*IQR ou > Q3 + 1.5*IQR
    df_copy['is_outlier'] = (df_copy[col] < Q1 - 1.5*IQR) | (df_copy[col] > Q3 + 1.5*IQR)

    return df_copy

def coherence_prix(df: pd.DataFrame, col_prix_unit: str, col_qte: str, col_prix_total: str) -> pd.DataFrame:
    """
    Vérifie la cohérence entre prix_total et prix_unitaire × quantité.
    
    Args:
        df (pd.DataFrame): Le DataFrame à analyser.
        col_prix_unit (str): Nom de la colonne prix unitaire.
        col_qte (str): Nom de la colonne quantité.
        col_prix_total (str): Nom de la colonne prix total.
        
    Returns:
        pd.DataFrame: Le DataFrame avec une colonne 'prix_incoherent' ajoutée.
    """
    df_copy = df.copy()
    
    # Calculer et arrondir à 2 décimales avant comparaison
    prix_calcule = (df_copy[col_prix_unit] * df_copy[col_qte]).round(2)
    prix_reel = df_copy[col_prix_total].round(2)
    df_copy['prix_incoherent'] = (prix_calcule != prix_reel)

    return df_copy

def nettoyer_texte(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """
    Nettoie les colonnes texte : espaces, casse, caractères spéciaux.
    
    Args:
        df (pd.DataFrame): Le DataFrame à modifier.
        col (str): Le nom de la colonne contenant le texte.
        
    Returns:
        pd.DataFrame: Le DataFrame avec le texte nettoyé.
    """
    df_copy = df.copy()
    
    # 1. Supprimer espaces multiples et début/fin (trim)
    df_copy[col] = df_copy[col].str.strip().str.replace(r'\s+', ' ', regex=True)
    
    # 2. Normaliser la casse (title case)
    df_copy[col] = df_copy[col].str.title()
    
    # 3. Caractères spéciaux (unidecode)
    df_copy[col] = df_copy[col].apply(lambda x: unidecode(x) if pd.notna(x) else x)
    
    return df_copy

def valider_categories(df: pd.DataFrame, col: str, categories_valides: list) -> pd.DataFrame:
    """
    Valide les catégories contre une liste de référence après nettoyage.
    
    Args:
        df (pd.DataFrame): Le DataFrame à valider.
        col (str): Le nom de la colonne contenant les catégories.
        categories_valides (list): Liste des catégories autorisées.
        
    Returns:
        pd.DataFrame: Le DataFrame avec une colonne 'categorie_invalide' ajoutée.
    """
    df_copy = df.copy()
    
    # 1. Nettoyer d'abord : strip + title
    df_copy[col] = df_copy[col].str.strip().str.title()
    
    # 2. Valider contre la liste de référence
    # ~ => not
    df_copy['categorie_invalide'] = ~df_copy[col].isin(categories_valides)
    
    return df_copy

