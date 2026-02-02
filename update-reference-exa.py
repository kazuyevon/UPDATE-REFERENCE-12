"""
Ce script permet de mettre à jour les références (set_id) des produits de l'atelier 12
via l'API de l'Imprimerie Européenne. Il effectue une recherche par préfixe,
modifie le set_id selon des règles spécifiques et renvoie les données à l'API.
"""

import requests
import sys
from datetime import datetime
import json
from login_ing import get_login 

# Récupération des identifiants de connexion (API Key et Bearer Token) via le module centralisé
headers = get_login()
if headers is None:
    # Si l'authentification échoue, on affiche un message et on arrête le script
    input("Problème de login. Appuyez sur Entrée pour quitter...")
    sys.exit()

# Mise à jour des headers pour spécifier que nous envoyons du JSON dans les requêtes PUT
headers.update({'Content-Type': 'application/json'})

# Demande à l'utilisateur de saisir le début de la référence à rechercher
# Exemple : "CCAR-" ou "CPOS-"
nouvelle_reference = input("Entrez le début de la référence, 4 caractères mini : ")

# Validation de la longueur minimale pour éviter des recherches trop larges
if len(nouvelle_reference) < 4:
    print("Pas assez de caractères !")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()

count = 0
# Encodage du caractère '+' pour l'URL de recherche si nécessaire
nouvelle_reference = nouvelle_reference.replace("+", "%2B")

# URL initiale pour rechercher les produits contenant le préfixe saisi
url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?&order=set_id&search={nouvelle_reference}&contain=ExaprintProductsSize"

print("En recherche...")
response_product = requests.get(url_product, headers=headers)

if response_product.status_code != 200:
    print("Impossible de récupérer la liste de produits.")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()

# Si des produits sont trouvés dans la réponse
elif len(response_product.json()["data"]) > 0:
    # Récupération du nombre total de pages à parcourir
    counter = response_product.json()["pagination"]['page_count']
    product_list_references = []
    
    # Boucle sur toutes les pages pour récupérer l'intégralité des produits correspondants
    for i in range(counter):
        url_page = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?page={i}&order=set_id&search={nouvelle_reference}&contain=ExaprintProductsSize"
        response_page = requests.get(url_page, headers=headers)
        
        # Ajout des produits de la page actuelle à notre liste complète
        product_list_references = product_list_references + response_page.json()["data"]
        
        # Arrêt de la boucle s'il n'y a plus de page suivante
        if not response_page.json()["pagination"]["has_next_page"]:
            break
    
    # Traitement de chaque produit récupéré
    for product in product_list_references:
        # Date actuelle au format ISO pour les champs de mise à jour
        date_now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        
        id = product["id"]
        set_id = product["set_id"]
        products_size = product["exaprint_products_size"]
        
        # Application des règles métier de remplacement pour normaliser les set_id
        set_id = set_id.replace("NUM-J7-METAL BLC", "METAL BLC-NUM-J7")
        set_id = set_id.replace("OFF-J7-METAL BLC", "METAL BLC-OFF-J7")
        set_id = set_id.replace("NUM-J7-METAL N", "METAL N-NUM-J7")
        set_id = set_id.replace("OFF-J7-METAL N", "METAL N-OFF-J7")

        # Construction du payload JSON pour la mise à jour (PUT)
        json_update = {
            "id": product["id"],
            "set_id": set_id,
            "product_ref": product["product_ref"],
            "ing_discount_percent": product["ing_discount_percent"],
            "created_at": product.get("created_at", date_now),
            "updated_at": date_now,
            "exaprint_products_size": {
                "set_id": set_id,
                "product_ref": product["product_ref"],
                "openedFormatWidth": products_size.get("openedFormatWidth", "0.0"),
                "openedFormatLength": products_size.get("openedFormatLength", "0.0"),
                "closedFormatWidth": products_size.get("closedFormatWidth", "0.0"),
                "closedFormatLength": products_size.get("closedFormatLength", "0.0"),
                "weight": "0.000",
                "created_at": products_size.get("created_at", date_now)
            }
        }
        
        # Envoi de la mise à jour à l'endpoint spécifique du produit
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products/{id}"
        json_str = json.dumps(json_update)
        response_update = requests.put(url_update, headers=headers, data=json_str)
        
        # Incrémentation du compteur de succès
        count = count + 1
            
    print("Nombre de produits modifiés : ", count)
    input("Appuyez sur Entrée pour fermer la console...")
else:
    # Message si aucune donnée n'a été trouvée pour la recherche
    print("Aucun produit trouvé pour cette référence.")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()
