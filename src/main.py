"""
Pipeline principal de nettoyage et d'analyse des données de ventes de café.
"""

from pathlib import Path

# Imports des modules du projet
from src.data_loader import load_csv_data
from src.data_cleaner import (
    suppression_doublons,
    standardiser_dates,
    verif_prix_positif,
    uniformiser_prix,
    nettoyer_texte,
    valider_categories
)
from src.data_analyzer import (
    chiffre_d_affaire_total,
    ventes_par_categorie_de_produit,
    ventes_par_mois,
    top_10_vente,
    ticket_moyen,
    statistiques_descriptives
)

def main():
    """
    Fonction principale qui exécute le pipeline complet.
    """
    print("🚀 Démarrage du pipeline de nettoyage des données de café...")
    
    # ===== 1. CHARGEMENT DES DONNÉES =====
    print("\n📊 1. Chargement des données...")
    try:
        raw_data_path = Path("data/raw/dirty_cafe_sales.csv")
        df_raw = load_csv_data(raw_data_path)
        print(f"✅ Données chargées : {len(df_raw)} lignes, {len(df_raw.columns)} colonnes")
    except Exception as e:
        print(f"❌ Erreur lors du chargement : {e}")
        return
    
    # ===== 2. NETTOYAGE DES DONNÉES =====
    print("\n🧹 2. Nettoyage des données...")
    
    # Copie de travail
    df_clean = df_raw.copy()
    
    # Suppression des doublons
    df_clean = suppression_doublons(df_clean)
    print(f"   - Doublons supprimés : {len(df_raw) - len(df_clean)} lignes")
    
    # Standardisation des dates
    if 'Transaction Date' in df_clean.columns:
        df_clean = standardiser_dates(df_clean, 'Transaction Date')
        print("   - Dates standardisées au format ISO 8601")
    
    # Nettoyage des prix
    if 'Total Spent' in df_clean.columns:
        df_clean = verif_prix_positif(df_clean, 'Total Spent', 'abs')
        df_clean = uniformiser_prix(df_clean, 'Total Spent')
        print("   - Prix nettoyés et uniformisés")
    
    # Nettoyage des textes (noms de produits et catégories)
    text_columns = ['Item', 'Categorie']
    for col in text_columns:
        if col in df_clean.columns:
            df_clean = nettoyer_texte(df_clean, col)
            print(f"   - Texte nettoyé pour la colonne '{col}'")
    
    # Validation des catégories
    if 'Categorie' in df_clean.columns:
        categories_valides = ["Coffee", "Tea", "Pastry", "Juice", "Sandwich", "Smoothie"]
        df_clean = valider_categories(df_clean, 'Categorie', categories_valides)
        nb_invalides = df_clean['categorie_invalide'].sum()
        print(f"   - Catégories validées : {nb_invalides} catégories invalides détectées")
    
    print(f"✅ Nettoyage terminé : {len(df_clean)} lignes conservées")
    
    # ===== 3. SAUVEGARDE DES DONNÉES NETTOYÉES =====
    print("\n💾 3. Sauvegarde des données nettoyées...")
    try:
        processed_path = Path("data/processed/cafe_sales_clean.csv")
        processed_path.parent.mkdir(parents=True, exist_ok=True)
        df_clean.to_csv(processed_path, index=False)
        print(f"✅ Données sauvegardées : {processed_path}")
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde : {e}")
    
    # ===== 4. ANALYSES =====
    print("\n📈 4. Analyses des données...")
    
    try:
        # Chiffre d'affaires total
        ca_total = chiffre_d_affaire_total(df_clean)
        print(f"   - Chiffre d'affaires total : {ca_total:.2f}€")
        
        # Ticket moyen
        ticket_moy = ticket_moyen(df_clean)
        print(f"   - Ticket moyen : {ticket_moy:.2f}€")
        
        # Statistiques descriptives sur les montants
        stats = statistiques_descriptives(df_clean, 'Total Spent')
        print("   - Statistiques Total Spent :")
        print(f"     • Moyenne : {stats['moyenne']:.2f}€")
        print(f"     • Médiane : {stats['mediane']:.2f}€")
        print(f"     • Écart-type : {stats['ecart_type']:.2f}€")
        
        # Top 10 des produits
        top_10 = top_10_vente(df_clean)
        print("   - Top 3 des produits :")
        for i, row in top_10.head(3).iterrows():
            print(f"     {i+1}. {row['Item']} : {row['Total Spent']:.2f}€")
        
        # Ventes par catégorie
        ventes_cat = ventes_par_categorie_de_produit(df_clean)
        print("   - Ventes par catégorie (top 3) :")
        ventes_cat_sorted = ventes_cat.sort_values('Total Spent', ascending=False)
        for i, row in ventes_cat_sorted.head(3).iterrows():
            print(f"     • {row['Categorie']} : {row['Total Spent']:.2f}€")
        
        # Ventes par mois
        ventes_mensuel = ventes_par_mois(df_clean)
        print(f"   - Évolution mensuelle ({len(ventes_mensuel)} mois analysés)")
        
    except Exception as e:
        print(f"❌ Erreur lors des analyses : {e}")
    
    # ===== 5. RAPPORTS =====
    print("\n📋 5. Génération des rapports...")
    try:
        # Sauvegarde des analyses
        reports_path = Path("data/processed/reports")
        reports_path.mkdir(parents=True, exist_ok=True)
        
        # Sauvegarde des analyses principales
        top_10.to_csv(reports_path / "top_10_produits.csv", index=False)
        ventes_cat.to_csv(reports_path / "ventes_par_categorie.csv", index=False)
        ventes_mensuel.to_csv(reports_path / "ventes_mensuelles.csv", index=False)
        
        print(f"✅ Rapports sauvegardés dans {reports_path}")
        
    except Exception as e:
        print(f"❌ Erreur lors de la génération des rapports : {e}")
    
    print("\n🎉 Pipeline terminé avec succès !")

if __name__ == "__main__":
    main()
