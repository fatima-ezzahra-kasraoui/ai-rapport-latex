# Matrices du rapport AgentShield AI

Depuis la racine du rapport, exécuter `python matrices.py` avec Matplotlib. La commande utilise les sources archivées et les agrégats de `matrices_extraits.json`. L’option `--refresh` relit le projet voisin `../ai_pfs/ai-service` et remplace cet extrait. Aucune inférence ni prédiction individuelle nouvelle. Les listes numériques suivent l’ordre TN, FP, FN, TP. Les lignes correspondent aux classes réelles. L’exactitude est calculée avant arrondi.

## Origine des figures cm_*.pdf

Les noms de fichiers sans chemin dans l’extrait viennent de `evaluation/results/`, sauf les deux fichiers de phishing issus de `pretrained/phishing_v4/`.

| Figure | Données et protocole |
|---|---|
| a125, a678 | Archives locales guard_a_selection_20261128 et 20261201, champ candidates.confusion par candidat mesuré. Développement de sélection. PIGuard sans mesure. |
| aval | classifier_comparison_validation du 15 novembre, puis guard_a_validation du 28 novembre et du 15 décembre à 13 h 34 et 13 h 37 UTC. Le relevé du garde sans classifieur du 15 novembre reproduit les comptes des règles. |
| b, bval | Archives locales guard_b_validation du 28 novembre et guard_b_injecagent_validation du 16 novembre, puis guard_b_validation du 15 novembre et du 15 décembre. Les noms horodatés sont conservés dans l’extrait. Seuil 0,50 pour A et B. |
| c | engine_and_guard_c.md, tableau des 12 paires et 3 limites, ordre original. Les trois dernières paires sont cohérentes. Pas de test indépendant des embeddings ni du juge. |
| dval, person | guard_d_validation des 15 et 28 novembre, Presidio désactivé, puis dlp_person_20261210.json, before et after. |
| d0, d4 | Archive guard_d_v2_test_20261215_E1-E8.json, systems puis decision_confusion. Orientation attendue vers obtenue selon evaluation/guard_d_v2/run.py. Les 219 textes contiennent 181 entités de référence. Aucun TN par entité dans micro. |
| dlp | dlp_context/dlp_context_20261215.json, confusion par politique, selon evaluation/dlp_context_eval.py. Oracle de référence sur scénarios de conformité. |
| v1, v2, diag, horizon | phishing_v4_20261215.md, lignes 64–87, 221–248, 285–293 et 330–338. Diagnostic emails_blind, emails_blind2 et emails_modern. Sélection V2 sur la moitié évaluation de Dev. |
| dev | training_results.json, baseline puis history.metrics, seuil 0,5 sur 360 messages de développement. |
| test | validation_results.json, champ results. Le statut COMPARATIVE_BENCHMARK porte sur le test réutilisé, distinct de la validation de développement. |

Pour d0, d4 et dlp, ALLOW est la classe négative. Toute autre décision constitue une intervention. La diagonale peut donc inclure une intervention de type incorrect. Cette exactitude ne remplace ni celle des décisions détaillées ni le F1 de reconnaissance des entités.

## Vérification des reconstructions

Le diagnostic comporte 162 positifs et 322 négatifs. Pour V2, le programme parcourt tous les nombres de positifs de 1 à 1 417. Pour chaque support, rappel et FPR déterminent chacun au plus un numérateur entier, car la largeur de l’intervalle d’arrondi multipliée par le support est inférieure à 1. Les quatre rapports TP/(TP+FP), TP/P, 2TP/(P+TP+FP) et FP/(N−P) doivent reproduire les valeurs publiées à ±0,005 point, bornes incluses. Les valeurs 0 et 100 du diagnostic sont aussi contraintes par les autres métriques et les supports. Toute absence ou multiplicité de solutions interrompt la génération. Les effectifs publiés de V1 hybride concordent avec ce calcul.

Les essais intermédiaires phishing_selection de 542, 1 109, 1 522 ou 1 610 messages concernent des partitions différentes. Ils ne sont pas utilisés pour remplir le tableau V2. Les campagnes de réglage, les répétitions techniques et les essais postérieurs au test ne sont pas traités comme des tests supplémentaires.
