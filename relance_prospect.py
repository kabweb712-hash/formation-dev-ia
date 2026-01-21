# Simulation d'appels
reponse = "non"
tentatives = 0
max_tentatives = 3

while reponse == "non" and tentatives < max_tentatives:
    tentatives = tentatives + 1
    print(f"📞 Tentative {tentatives} : Appel en cours...")
    
    # Simulation : le prospect dit "oui" à la 2ème tentative
    if tentatives == 2:
        reponse = "oui"

if reponse == "oui":
    print("✅ Vente conclue !")
else:
    print("❌ Prospect perdu après 3 tentatives")
