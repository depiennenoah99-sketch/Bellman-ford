
import argparse
import math
import sys


def lire_graphe(nom_fichier):
    """
    Lit le fichier et construit la liste des sommets
    ainsi que la liste des arêtes.
    
    Format : sommet_depart sommet_arrivee poids
    """
    sommets = set()
    aretes = []

    try:
        with open(nom_fichier, "r", encoding="utf-8") as fichier:
            for numero, ligne in enumerate(fichier, start=1):
                ligne = ligne.strip()

                # Ignorer les lignes vides et les commentaires
                if not ligne or ligne.startswith("#"):
                    continue

                elements = ligne.split()

                if len(elements) != 3:
                    raise ValueError(
                        f"Ligne {numero} : format incorrect."
                    )

                depart, arrivee, poids_texte = elements

                try:
                    poids = float(poids_texte)
                except ValueError:
                    raise ValueError(
                        f"Ligne {numero} : poids invalide."
                    )

                if not math.isfinite(poids):
                    raise ValueError(
                        f"Ligne {numero} : le poids doit être fini."
                    )

                sommets.add(depart)
                sommets.add(arrivee)

                aretes.append((depart, arrivee, poids))

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Le fichier '{nom_fichier}' est introuvable."
        )

    if not sommets:
        raise ValueError("Le graphe est vide.")

    return list(sommets), aretes


def bellman_ford(sommets, aretes, source):
    """
    Implémente l'algorithme de Bellman-Ford.

    Retourne les distances, les prédécesseurs
    et indique si un cycle négatif accessible existe.
    """

    # Initialisation des distances
    distances = {sommet: float("inf") for sommet in sommets}
    predecesseurs = {sommet: None for sommet in sommets}

    distances[source] = 0

    nombre_sommets = len(sommets)

    # Relaxation des arêtes : V - 1 itérations maximum
    for _ in range(nombre_sommets - 1):

        changement = False

        for depart, arrivee, poids in aretes:

            if distances[depart] != float("inf"):

                nouvelle_distance = distances[depart] + poids

                if nouvelle_distance < distances[arrivee]:
                    distances[arrivee] = nouvelle_distance
                    predecesseurs[arrivee] = depart
                    changement = True

        # Arrêt anticipé si aucune distance ne change
        if not changement:
            break

    # Détection d'un cycle de poids négatif accessible
    cycle_negatif = False

    for depart, arrivee, poids in aretes:

        if distances[depart] != float("inf"):

            if distances[depart] + poids < distances[arrivee]:
                cycle_negatif = True
                break

    return distances, predecesseurs, cycle_negatif


def reconstruire_chemin(source, destination, predecesseurs):
    """
    Reconstruit le chemin entre la source
    et le sommet de destination.
    """

    chemin = []
    courant = destination

    while courant is not None:
        chemin.append(courant)

        if courant == source:
            break

        courant = predecesseurs[courant]

    chemin.reverse()

    if not chemin or chemin[0] != source:
        return None

    return chemin


def afficher_resultats(source, sommets, distances, predecesseurs):
    """
    Affiche les distances minimales et les chemins.
    """

    print(f"\nPlus courts chemins depuis le nœud {source} :")
    print("-" * 55)

    for destination in sommets:

        if distances[destination] == float("inf"):
            print(f"Vers {destination} : inaccessible")
            continue

        chemin = reconstruire_chemin(
            source, destination, predecesseurs
        )

        distance = distances[destination]

        # Éviter les affichages comme 4.0
        distance_affichee = (
            int(distance) if distance.is_integer() else distance
        )

        if chemin is None:
            print(f"Vers {destination} : chemin indisponible")
        else:
            chemin_affiche = " -> ".join(chemin)

            print(
                f"Vers {destination} : "
                f"distance = {distance_affichee}, "
                f"chemin : {chemin_affiche}"
            )


def main():
    """
    Fonction principale du programme.
    """

    parser = argparse.ArgumentParser(
        description="Calcul des plus courts chemins avec Bellman-Ford."
    )

    parser.add_argument(
        "fichier",
        help="Chemin vers le fichier contenant le graphe."
    )

    parser.add_argument(
        "-s", "--source",
        help="Sommet source (par défaut : premier sommet du graphe)."
    )

    args = parser.parse_args()

    try:
        # Lecture du graphe
        sommets, aretes = lire_graphe(args.fichier)

        # Choix de la source
        source = args.source if args.source is not None else sommets[0]

        if source not in sommets:
            raise ValueError(
                f"Le sommet source '{source}' n'existe pas dans le graphe."
            )

        print(f"Nombre de sommets : {len(sommets)}")
        print(f"Nombre d'arêtes : {len(aretes)}")

        # Exécution de Bellman-Ford
        distances, predecesseurs, cycle_negatif = bellman_ford(
            sommets, aretes, source
        )

        # Vérification des cycles négatifs
        if cycle_negatif:
            print("\nALERTE : un cycle de poids négatif accessible "
                  "depuis la source a été détecté.")

            print(
                "Les plus courts chemins ne sont pas définis "
                "pour tous les sommets concernés."
            )
            return

        # Affichage des résultats
        afficher_resultats(
            source, sommets, distances, predecesseurs
        )

    except (ValueError, FileNotFoundError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
