
import pandas as pd
import os


# ==========================================
# 1. CONFIGURATION DES DOSSIERS
# ==========================================

RAW_FILE = "raw/books.json"
PROCESSED_DIR = "processed"
OUTPUT_FILE = os.path.join(
    PROCESSED_DIR,
    "books_processed.csv"
)

# Créer le dossier processed s'il n'existe pas
os.makedirs(PROCESSED_DIR, exist_ok=True)


# ==========================================
# 2. CHARGEMENT DES DONNEES RAW
# ==========================================

df = pd.read_json(RAW_FILE)

print("========== DONNEES RAW ==========")
print("Nombre de livres :", len(df))
print("Dimensions initiales :", df.shape)

# Afficher les premières lignes
print(df.head())

# Afficher les types de données
print("\nInformations sur les données :")
df.info()


# ==========================================
# 3. NETTOYAGE DES DONNEES
# ==========================================

# Nettoyer les titres
df["title"] = df["title"].str.strip()

# Nettoyer et convertir les prix en nombres décimaux
df["price"] = (
    df["price"]
    .astype("string")
    .str.replace("£", "", regex=False)
    .astype(float)
)

# Convertir les notes textuelles en valeurs numériques
rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["rating"] = df["rating"].map(rating_mapping)

# Standardiser la disponibilité
df["availability"] = (
    df["availability"]
    .astype("string")
    .str.strip()
    .str.lower()
)

# Supprimer les doublons selon le titre
df = df.drop_duplicates(subset=["title"])


# ==========================================
# 4. VERIFICATION DES DONNEES
# ==========================================

print("\n========== CONTROLE QUALITE ==========")

# Vérifier les valeurs manquantes
print("\nValeurs manquantes :")
print(df.isnull().sum())

# Vérifier les doublons restants
print("\nNombre de doublons :", df.duplicated().sum())

# Afficher les types après transformation
print("\nTypes de données après nettoyage :")
print(df.dtypes)


# ==========================================
# 5. PREPARATION DU DATASET PROCESSED
# ==========================================

# Organiser les colonnes
df = df[
    [
        "title",
        "price",
        "availability",
        "rating",
        "product_url",
        "image_url",
        "page_url"
    ]
]


# ==========================================
# 6. EXPORT DES DONNEES PROCESSED
# ==========================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== EXPORT TERMINE ==========")
print("Fichier créé :", OUTPUT_FILE)
print("Nombre de livres traités :", len(df))
print("Dimensions finales :", df.shape)

# Afficher le résultat final
print("\nAperçu des données traitées :")
print(df.head())
