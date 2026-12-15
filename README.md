# AgentShield AI — rapport V0.6

Rapport collectif organisé par mécanismes de sécurité : contexte, état de l’art, Guard A, Guards B/C/D, Phishing Guard, synthèse du moteur, puis chapitre agent/frontend à compléter. Le texte est justifié, les figures et tableaux sont légendés. Le titre officiel est conservé.

## Compilation
Importer le ZIP dans Overleaf, sélectionner `main.tex`, pdfLaTeX et Biber ; ou exécuter `latexmk -pdf main.tex` depuis ce dossier. Les PNG sont déjà générés, les diagrammes sont éditables en TikZ. Les sources documentaires internes sélectionnées sont dans `sources/`. Ne pas exécuter les artefacts de modèles pour compiler le rapport.

## Consignes au groupe
Compléter le chapitre 7 : besoins et cas d’utilisation, agent et architecture, backend/frontend, intégration et évaluation globale. Compléter la date et les signatures de la déclaration, les remerciements et la conclusion ; ne pas répéter les chapitres de sécurité. Budget : environ 50 pages pour le bloc déjà rédigé ; rapport collectif final jusqu’à 90 pages, bibliographie comprise. La version V0.6 comporte 48 pages, y compris les préliminaires et les réserves à compléter. Vérifier la pagination après ajout des contenus et privilégier des captures et schémas synthétiques.

## Vérification
Les résultats sont ceux des fichiers fournis et de la synthèse expérimentale antérieure. Aucun entraînement ni test de sécurité n’a été relancé. Les graphiques LLM proviennent de benchmarks publics historiques, pas de tests du groupe. Les résultats des Guards correspondent à des protocoles distincts et ne sont pas directement comparables.
