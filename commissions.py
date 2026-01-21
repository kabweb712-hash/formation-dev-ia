vendeurs = ["Sophie", "Marc", "Julie", "Tom", "Nina"]
chiffres_affaires = [15000, 22000, 18000, 30000, 12000]

# Parcours chaque vendeur
for i in range(len(vendeurs)):
    vendeur = vendeurs[i]
    ca = chiffres_affaires[i]
    if ca > 20000:
        commission = ca * 0.15 # Bonus !
    else:
        commission = ca * 0.10 # Normal

    print(f"{vendeur} a généré {ca}€ -> Commission : {commission:.2f}€")
