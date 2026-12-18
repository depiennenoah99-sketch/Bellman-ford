
# Projet : Algorithme de Bellman-Ford

## 1. Présentation

Ce projet implémente l'algorithme de Bellman-Ford en Python.

Il permet de calculer les plus courts chemins depuis un sommet
source vers tous les autres sommets d'un graphe orienté et pondéré.

L'algorithme prend en charge les poids négatifs et détecte
les cycles de poids négatif accessibles depuis la source.

## 2. Prérequis

- Python 3.8 ou supérieur.
- Aucune bibliothèque externe nécessaire.

## 3. Installation

Télécharger ou cloner le dépôt GitHub.

Ouvrir un terminal dans le dossier du projet.

## 4. Utilisation

Exécution avec le sommet source par défaut :

python main.py graphes/graphe_simple.txt

Exécution avec un sommet source spécifié :

python main.py graphes/graphe-simple.txt --source A

Autre syntaxe :

python main.py graphes/graphe-simple.txt -s A

## 5. Format du fichier d'entrée

Chaque ligne représente une arête :

sommet_depart sommet_arrivee poids

Exemple :

A B 4
A C 2
B C -3

Les séparateurs peuvent être des espaces ou des tabulations.

Les poids peuvent être positifs, négatifs ou décimaux.

## 6. Fonctionnement de l'algorithme

1. Initialisation :
   - Distance de la source = 0.
   - Distance des autres sommets = infini.

2. Relaxation :
   - Parcours de toutes les arêtes.
   - Mise à jour des distances si un chemin plus court est trouvé.
   - Répétition au maximum V - 1 fois.

3. Détection :
   - Parcours supplémentaire des arêtes.
   - Détection d'un cycle de poids négatif accessible.

4. Reconstruction :
   - Utilisation des prédécesseurs pour reconstruire les chemins.

## 7. Complexité algorithmique

Soit :
- V : nombre de sommets.
- E : nombre d'arêtes.

Complexité temporelle :
O(V × E)

Complexité spatiale :
O(V + E)

La complexité temporelle respecte les exigences du projet.

## 8. Tests

Trois fichiers de test sont fournis :

- graphe-simple.txt : graphe avec poids positifs.
- graphe-neg.txt : graphe avec poids négatifs sans cycle négatif.
- graphe-negcycle.txt : graphe avec cycle négatif.

## 9. Gestion des erreurs

Le programme gère notamment :

- Fichier inexistant.
- Fichier vide.
- Format incorrect.
- Poids non numérique ou non fini.
- Sommet source inexistant.
- Sommets inaccessibles.
- Cycle de poids négatif accessible.
