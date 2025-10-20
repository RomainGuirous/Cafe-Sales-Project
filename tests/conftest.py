import pytest
import pandas as pd

# -------------------------
# FIXTURE: DataFrame exemple avec différents cas
# -------------------------
@pytest.fixture
def sample_dataframe():
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Coffee", "Coffee", "Juice", "Tea"],
        "categorie": ["coffee", "Tea", "Chocolate", "Coffee", "coffee", "Juice", None],
        "prix_unitaire": [2.5, 1.5, 3.0, 2.5, -2.5, 1.2, 1.5],
        "quantite": [3, 5, None, 2, 1, 2, 3],
        "date_achat": ["01/03/2023", "2023-03-02", "03-03-2023", "03.03.2023", "2023-03-05", "invalid_date", "2023-03-07"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: sample_dataframe dates uniformisées yyyy-mm-jj (mais séparateurs différents)
# -------------------------
@pytest.fixture
def sample_dataframe_different_format_date():
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Coffee", "Coffee", "Juice", "Tea"],
        "categorie": ["coffee", "Tea", "Chocolate", "Coffee", "coffee", "Juice", None],
        "prix_unitaire": [2.5, 1.5, 3.0, 2.5, -2.5, 1.2, 1.5],
        "quantite": [3, 5, None, 2, 1, 2, 3],
        "date_achat": ["2023/03/01", "2023-03-02", "2023-03-03", "2023.03.03", "2023-03-05", "invalid_date", "2023-03-07"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: sample_dataframe dates uniformisées yyyy-mm-jj
# -------------------------
@pytest.fixture
def sample_dataframe_date_unique_format():
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Coffee", "Coffee", "Juice", "Tea"],
        "categorie": ["coffee", "Tea", "Chocolate", "Coffee", "coffee", "Juice", None],
        "prix_unitaire": [2.5, 1.5, 3.0, 2.5, -2.5, 1.2, 1.5],
        "quantite": [3, 5, None, 2, 1, 2, 3],
        "date_achat": ["2023-03-01", "2023-03-02", "2023-03-03", "2023-03-03", "2023-03-05", None, "2023-03-07"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: sample_dataframe avec prix_unitaire <0 => 0
# -------------------------
@pytest.fixture
def sample_dataframe_negative_zero():
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Coffee", "Coffee", "Juice", "Tea"],
        "categorie": ["coffee", "Tea", "Chocolate", "Coffee", "coffee", "Juice", None],
        "prix_unitaire": [2.5, 1.5, 3.0, 2.5, 0, 1.2, 1.5],
        "quantite": [3, 5, None, 2, 1, 2, 3],
        "date_achat": ["01/03/2023", "2023-03-02", "03-03-2023", "03.03.2023", "2023-03-05", "invalid_date", "2023-03-07"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec prix_unitaire <0 => abs(prix_unitaire)
# -------------------------
@pytest.fixture
def sample_dataframe_negative_abs():
    data = {
        "id": [1, 2, 3, 4, 5, 6, 7],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Coffee", "Coffee", "Juice", "Tea"],
        "categorie": ["coffee", "Tea", "Chocolate", "Coffee", "coffee", "Juice", None],
        "prix_unitaire": [2.5, 1.5, 3.0, 2.5, 2.5, 1.2, 1.5],
        "quantite": [3, 5, None, 2, 1, 2, 3],
        "date_achat": ["01/03/2023", "2023-03-02", "03-03-2023", "03.03.2023", "2023-03-05", "invalid_date", "2023-03-07"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec prix mal formatés (virgules, trop de décimales)
# -------------------------
@pytest.fixture
def dataframe_prix_mal_formates():
    data = {
        "id": [1, 2, 3, 4, 5],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Juice", "Soda"],
        "prix_unitaire": ["2,50", "1.555", 3.14159, "4,99", 2.0],
        "quantite": [1, 2, 1, 3, 2]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec prix bien formatés (2 décimales, float)
# -------------------------
@pytest.fixture
def dataframe_prix_bien_formates():
    data = {
        "id": [1, 2, 3, 4, 5],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Juice", "Soda"],
        "prix_unitaire": [2.50, 1.56, 3.14, 4.99, 2.00],
        "quantite": [1, 2, 1, 3, 2]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec valeurs aberrantes dans prix_unitaire
# -------------------------
@pytest.fixture
def dataframe_avec_aberrantes():
    data = {
        "id": [1, 2, 3, 4, 5, 6],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Juice", "Soda", "Special"],
        "prix_unitaire": [2.50, 1.50, 3.00, 2.00, 50.00, 1.80],  # 50.00 est aberrante
        "quantite": [1, 2, 1, 3, 2, 1]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec colonne is_outlier ajoutée
# -------------------------
@pytest.fixture
def dataframe_avec_outlier_detectees():
    data = {
        "id": [1, 2, 3, 4, 5, 6],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Juice", "Soda", "Special"],
        "prix_unitaire": [2.50, 1.50, 3.00, 2.00, 50.00, 1.80],
        "quantite": [1, 2, 1, 3, 2, 1],
        "is_outlier": [False, False, False, False, True, False]  # Seul 50.00 est aberrante
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame propre (sans valeurs manquantes)
# -------------------------
@pytest.fixture
def clean_dataframe():
    data = {
        "id": [1, 2, 3, 4, 5],
        "nom_produit": ["Coffee", "Tea", "Chocolate", "Juice", "Soda"],
        "categorie": ["coffee", "Tea", "Chocolate", "Juice", "Soft"],
        "prix_unitaire": [2.5, 1.5, 3.0, 1.2, 2.0],
        "quantite": [3, 5, 2, 4, 1],
        "date_achat": ["2023-03-01", "2023-03-02", "2023-03-03", "2023-03-04", "2023-03-05"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame où CHAQUE ligne contient au moins une valeur manquante
# -------------------------
@pytest.fixture
def dataframe_every_row_has_na():
    data = {
        "id": [1, 2, 3],
        "nom_produit": [None, "Tea", "Soda"],
        "categorie": [None, "Tea", None],
        "prix_unitaire": [None, 1.5, 2.0],
        "quantite": [3, None, None],
        "date_achat": [None, "2023-03-02", None]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: Copie dataframe_every_row_has_na, où chaque None est remplacé par Money
# -------------------------
@pytest.fixture
def dataframe_every_row_has_money():
    data = {
        "id": [1, 2, 3],
        "nom_produit": ["Money", "Tea", "Soda"],
        "categorie": ["Money", "Tea", "Money"],
        "prix_unitaire": ["Money", 1.5, 2.0],
        "quantite": [3, "Money", "Money"],
        "date_achat": ["Money", "2023-03-02", "Money"]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: A partir de dataframe_every_row_has_money, on remplace les None dans prix_unitaire par la moyenne
# -------------------------
@pytest.fixture
def dataframe_every_row_has_na_moyenne_prix_unitaire():
    data = {
        "id": [1, 2, 3],
        "nom_produit": [None, "Tea", "Soda"],
        "categorie": [None, "Tea", None],
        "prix_unitaire": [1.75, 1.5, 2.0],
        "quantite": [3, None, None],
        "date_achat": [None, "2023-03-02", None]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: A partir de dataframe_every_row_has_money, on remplace les None dans quantité par la médiane
# -------------------------
@pytest.fixture
def dataframe_every_row_has_na_mediane_quantite():
    data = {
        "id": [1, 2, 3],
        "nom_produit": [None, "Tea", "Soda"],
        "categorie": [None, "Tea", None],
        "prix_unitaire": [None, 1.5, 2.0],
        "quantite": [3, 3, 3],
        "date_achat": [None, "2023-03-02", None]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: A partir de dataframe_every_row_has_money, on remplace les None dans categorie par le mode
# -------------------------
@pytest.fixture
def dataframe_every_row_has_na_categorie_mode():
    data = {
        "id": [1, 2, 3],
        "nom_produit": [None, "Tea", "Soda"],
        "categorie": ["Tea", "Tea", "Tea"],
        "prix_unitaire": [None, 1.5, 2.0],
        "quantite": [3, None, None],
        "date_achat": [None, "2023-03-02", None]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURE: DataFrame avec doublons
# -------------------------
# iloc[:2] => seulement les 2 premières lignes
@pytest.fixture
def dataframe_with_duplicates(sample_dataframe):
    return pd.concat([sample_dataframe, sample_dataframe.iloc[:2]], ignore_index=True)

# -------------------------
# FIXTURE: DataFrame vide (pour tester les erreurs de load)
# -------------------------
@pytest.fixture
def empty_dataframe():
    return pd.DataFrame()

# -------------------------
# FIXTURE: Paramètres pour le nettoyage
# -------------------------
@pytest.fixture
def cleaning_params():
    return {
        "critical_columns": ["id", "nom_produit", "prix_unitaire"],
        "fillna_defaults": {"quantite": 1, "categorie": "Inconnu"},
        "price_columns": ["prix_unitaire"],
        "date_columns": ["date_achat"]
    }

# -------------------------
# FIXTURES: Pour tester la cohérence des prix
# -------------------------
@pytest.fixture
def dataframe_coherence_prix():
    """DataFrame avec des prix cohérents et incohérents."""
    data = {
        "id": [1, 2, 3, 4, 5],
        "prix_unitaire": [2.50, 3.00, 4.25, 1.80, 2.10],
        "quantite": [2, 3, 4, 5, 3],
        "prix_total": [5.00, 9.00, 17.00, 9.00, 6.30]  # ligne 3: incohérent (4.25*4=17 mais on a 17.00)
    }
    return pd.DataFrame(data)

@pytest.fixture
def dataframe_coherence_prix_expected():
    """DataFrame avec le résultat attendu de la vérification de cohérence."""
    data = {
        "id": [1, 2, 3, 4, 5],
        "prix_unitaire": [2.50, 3.00, 4.25, 1.80, 2.10],
        "quantite": [2, 3, 4, 5, 3],
        "prix_total": [5.00, 9.00, 17.00, 9.00, 6.30],
        "prix_incoherent": [False, False, False, False, False]  # Tous cohérents après arrondi
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURES: Pour tester le nettoyage de texte
# -------------------------
@pytest.fixture
def dataframe_texte_sale():
    """DataFrame avec des textes contenant des problèmes de formatage."""
    data = {
        "id": [1, 2, 3, 4, 5],
        "nom_produit": [
            "  café    latte  ",     # Espaces multiples
            "THÉ   VERT",            # Majuscules + espaces
            "  chocolat  chaud  ",    # Espaces début/fin/milieu
            "naïve   café",          # Accents + espaces
            "CRÈME    BRÛLÉE"        # Tout en majuscules + accents + espaces
        ]
    }
    return pd.DataFrame(data)

@pytest.fixture
def dataframe_texte_nettoye():
    """DataFrame avec le résultat attendu après nettoyage."""
    data = {
        "id": [1, 2, 3, 4, 5],
        "nom_produit": [
            "Cafe Latte",
            "The Vert", 
            "Chocolat Chaud",
            "Naive Cafe",
            "Creme Brulee"
        ]
    }
    return pd.DataFrame(data)

# -------------------------
# FIXTURES: Pour tester la validation de catégories
# -------------------------
@pytest.fixture
def dataframe_categories_mixtes():
    """DataFrame avec des catégories valides et invalides, format mixte."""
    data = {
        "id": [1, 2, 3, 4, 5, 6],
        "categorie": [
            "  coffee  ",      # Valide après nettoyage
            "TEA",             # Valide après nettoyage  
            "pastry",          # Valide après nettoyage
            "Pizza",           # Invalide
            " JUICE ",         # Valide après nettoyage
            "Hamburger"        # Invalide
        ]
    }
    return pd.DataFrame(data)

@pytest.fixture
def dataframe_categories_validees():
    """DataFrame avec le résultat attendu après validation."""
    data = {
        "id": [1, 2, 3, 4, 5, 6],
        "categorie": [
            "Coffee",          # Nettoyé
            "Tea",             # Nettoyé
            "Pastry",          # Nettoyé
            "Pizza",           # Nettoyé mais reste invalide
            "Juice",           # Nettoyé
            "Hamburger"        # Nettoyé mais reste invalide
        ],
        "categorie_invalide": [False, False, False, True, False, True]
    }
    return pd.DataFrame(data)

@pytest.fixture
def categories_valides_cafe():
    """Liste des catégories valides pour un café."""
    return ["Coffee", "Tea", "Pastry", "Juice", "Sandwich"]


#exemple cleaning_params:

# def test_fill_missing_values(sample_dataframe, cleaning_params):
#     df = sample_dataframe.copy()
    
#     # exemple simple : imputation par défaut
#     for col, default in cleaning_params["fillna_defaults"].items():
#         df[col].fillna(default, inplace=True)
    
#     assert df["quantite"].isna().sum() == 0
#     assert df["categorie"].isna().sum() == 0
