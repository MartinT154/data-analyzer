import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/ventes.csv")

# Afficher les données
print("\n📊 DONNÉES :")
print(df)
df["chiffre_affaires"] = df["prix"] * df["quantite"]

print("\n💰 CHIFFRE D'AFFAIRES :")
print(df)
total = df["chiffre_affaires"].sum()

print("\nTOTAL DES VENTES :", total, "€")
top_produit = df.groupby("produit")["quantite"].sum()

print("\n🏆 PRODUITS LES PLUS VENDUS :")
print(top_produit)
top_ville = df.groupby("ville")["chiffre_affaires"].sum()

print("\n🌍 VENTES PAR VILLE :")
print(top_ville)

ventes_produit = df.groupby("produit")["quantite"].sum()

ventes_produit.plot(kind="bar")

plt.title("Ventes par produit")
plt.xlabel("Produit")
plt.ylabel("Quantité vendue")

plt.show()
ventes_ville = df.groupby("ville")["chiffre_affaires"].sum()

ventes_ville.plot(kind="bar", color="orange")

plt.title("Chiffre d'affaires par ville")
plt.xlabel("Ville")
plt.ylabel("CA (€)")

plt.show()
df["chiffre_affaires"].plot(kind="hist", bins=5, color="green")

plt.title("Répartition du chiffre d'affaires")
plt.xlabel("CA")
plt.ylabel("Nombre de ventes")

plt.show()