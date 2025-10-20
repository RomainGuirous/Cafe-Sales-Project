import pytest
from src.data_cleaner import (
    suppression_doublons,
    colonnes_avec_na,
    suppression_ligne_si_valeur_manquante,
    remplacer_valeur,
    imputer_valeurs_manquantes,
    standardiser_dates,
    verif_prix_positif,
    uniformiser_prix,
    valeurs_aberrantes,
    coherence_prix,
    nettoyer_texte,
    valider_categories
)
import pandas as pd

def test_suppression_doublons(dataframe_with_duplicates, sample_dataframe):
    df = suppression_doublons(dataframe_with_duplicates)
    pd.testing.assert_frame_equal(sample_dataframe, df)

def test_colonnes_avec_na_work(sample_dataframe):
    df = colonnes_avec_na(sample_dataframe)
    assert df == ["categorie", "quantite"]

def test_suppression_ligne_si_valeur_manquante(clean_dataframe, dataframe_every_row_has_na):
    df_not_na_concat_na = pd.concat([clean_dataframe, dataframe_every_row_has_na], ignore_index=True)
    df = suppression_ligne_si_valeur_manquante(df_not_na_concat_na)
    df['quantite'] = df['quantite'].astype(clean_dataframe['quantite'].dtype)
    pd.testing.assert_frame_equal(clean_dataframe, df)
    # check_dtype=False => lors du concat, pd transforme "quantite" de int a float à cause des None
    #pd.testing.assert_frame_equal(clean_dataframe, df, check_dtype=False)

def test_remplacer_valeur(dataframe_every_row_has_na, dataframe_every_row_has_money):
    df = remplacer_valeur(dataframe_every_row_has_na, None, "Money")
    pd.testing.assert_frame_equal(dataframe_every_row_has_money, df, check_dtype=False)

def test_imputer_valeurs_manquantes_moyenne(
        dataframe_every_row_has_na,
        dataframe_every_row_has_na_moyenne_prix_unitaire,
        ):
    df = imputer_valeurs_manquantes(dataframe_every_row_has_na, "prix_unitaire", "moyenne")
    pd.testing.assert_frame_equal(dataframe_every_row_has_na_moyenne_prix_unitaire, df)

def test_imputer_valeurs_manquantes_mediane(
        dataframe_every_row_has_na,
        dataframe_every_row_has_na_mediane_quantite,
        ):
    df = imputer_valeurs_manquantes(dataframe_every_row_has_na, "quantite", "mediane")
    pd.testing.assert_frame_equal(dataframe_every_row_has_na_mediane_quantite, df, check_dtype=False)

def test_imputer_valeurs_manquantes_mode(
        dataframe_every_row_has_na,
        dataframe_every_row_has_na_categorie_mode,
        ):
    df = imputer_valeurs_manquantes(dataframe_every_row_has_na, "categorie", "mode")
    pd.testing.assert_frame_equal(dataframe_every_row_has_na_categorie_mode, df, check_dtype=False)

def test_imputer_valeurs_manquantes_erreur(dataframe_every_row_has_na, strategy="erreur"):
    with pytest.raises(ValueError, match=f"Stratégie '{strategy}' non reconnue. Utilisez 'valeur', 'moyenne', 'mediane' ou 'mode'."):
        imputer_valeurs_manquantes(dataframe_every_row_has_na, "categorie", "erreur")

def test_standardiser_dates(sample_dataframe_different_format_date, sample_dataframe_date_unique_format):
    df = standardiser_dates(sample_dataframe_different_format_date, "date_achat")
    pd.testing.assert_frame_equal(sample_dataframe_date_unique_format, df)

def test_verif_prix_positif_zero(sample_dataframe_negative_zero, sample_dataframe):
    df = verif_prix_positif(sample_dataframe, "prix_unitaire", "zero")
    pd.testing.assert_frame_equal(sample_dataframe_negative_zero, df)
    
def test_verif_prix_positif_abs(sample_dataframe_negative_abs, sample_dataframe):
    df = verif_prix_positif(sample_dataframe, "prix_unitaire", "abs")
    pd.testing.assert_frame_equal(sample_dataframe_negative_abs, df)

def test_uniformiser_prix(dataframe_prix_mal_formates, dataframe_prix_bien_formates):
    df = uniformiser_prix(dataframe_prix_mal_formates, "prix_unitaire")
    pd.testing.assert_frame_equal(dataframe_prix_bien_formates, df)

def test_valeurs_aberrantes(dataframe_avec_aberrantes, dataframe_avec_outlier_detectees):
    df = valeurs_aberrantes(dataframe_avec_aberrantes, "prix_unitaire")
    pd.testing.assert_frame_equal(dataframe_avec_outlier_detectees, df)

def test_coherence_prix(dataframe_coherence_prix, dataframe_coherence_prix_expected):
    df = coherence_prix(dataframe_coherence_prix, "prix_unitaire", "quantite", "prix_total")
    pd.testing.assert_frame_equal(dataframe_coherence_prix_expected, df)

def test_nettoyer_texte(dataframe_texte_sale, dataframe_texte_nettoye):
    df = nettoyer_texte(dataframe_texte_sale, "nom_produit")
    pd.testing.assert_frame_equal(dataframe_texte_nettoye, df)

def test_valider_categories(dataframe_categories_mixtes, dataframe_categories_validees):
    df = valider_categories(dataframe_categories_mixtes, "categorie", ["Coffee", "Tea", "Pastry", "Juice", "Sandwich"])
    pd.testing.assert_frame_equal(dataframe_categories_validees, df)