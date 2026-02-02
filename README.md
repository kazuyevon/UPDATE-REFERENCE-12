# Mise à jour des Références Produit - Atelier 12

## Description
Ce projet automatise la mise à jour et la normalisation des références produits de l'**Atelier 12** au sein du catalogue de l'**Imprimerie Européenne**. Il permet de rechercher massivement des produits par préfixe et d'appliquer des règles de renommage précises sur les identifiants de configuration (`set_id`).

## Problématique Métier
Pour une plateforme comme l'**Imprimerie Européenne**, la cohérence des données internes est critique pour le suivi de production. Les produits provenant de l'**Atelier 12** peuvent présenter des nomenclatures de références internes incohérentes ou inversées suite à des mises à jour système ou des imports de flux.

**Le problème identifié :**
Bien que ces références soient strictement **internes** et invisibles pour le client final, leur structure (ex: `NUM-J7-METAL BLC`) pose problème pour :
1.  **L'identification rapide** par les opérateurs de l'atelier lors du traitement des commandes.
2.  **L'organisation logistique** et le tri interne des dossiers de fabrication.
3.  **Le suivi statistique** et la gestion des flux de matériaux au sein d'Imprimerie Européenne.

Ce script résout cette problématique en normalisant ces identifiants (ex: `NUM-J7-METAL BLC` devient `METAL BLC-NUM-J7`), facilitant ainsi la communication technique entre les systèmes et l'Atelier 12.

## Fonctionnalités
- **Authentification Centralisée** : Utilise le module `login_ing` pour une gestion sécurisée des accès API.
- **Recherche Flexible** : Recherche par préfixe avec validation de sécurité (4 caractères minimum).
- **Gestion de la Pagination** : Récupère l'intégralité des produits correspondants, même sur plusieurs pages de l'API.
- **Transformation Automatique** : Applique des règles de remplacement strictes pour normaliser les `set_id`.
- **Mise à jour en Temps Réel** : Met à jour les données techniques du produit et de sa configuration via l'API.

## Installation
Assurez-vous d'avoir Python installé et les dépendances nécessaires :
```bash
pip install requests
```

## Configuration
Le script nécessite les fichiers suivants dans le même répertoire :
- `login_ing.py` : Module de gestion de l'authentification.
- `config.data` : Contient vos identifiants (login, password, api_key).

## Utilisation
Lancez le script principal :
```bash
python update-reference-exa.py
```
Saisissez le début de la référence (ex: `CCAR`) lorsqu'il est demandé. Le script s'occupera du reste.

---
*Note : Ce projet est strictement confidentiel et destiné à l'usage interne de l'Imprimerie Européenne.*
