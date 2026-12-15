# Audit documentaire V0.5 — dépôt ai_pfs-main (2).zip

- A : sélection LogReg attestée par docs/adr-002-selection-multimodele.md ; résultats historiques ML/DL conservés dans sources/. Aucun artefact Guard A sérialisé trouvé dans le nouveau ZIP. Le code charge un modèle si disponible ou fonctionne en mode règles seules ; l’ensemble TF-IDF/HF est optionnel. Ne pas confondre sélection expérimentale et modèle effectivement chargé.
- B : code content_guard.py et content_sanitizer.py, classifieur partagé avec A (api/security.py). Validation interne du 28/11 et InjecAgent historique du 16/11 : configurations et corpus différents.
- C : tool_guard.py et coherence.py, documentation docs/ai-service-engine.md : mesures lexicales de développement, pas de benchmark indépendant du juge ou des embeddings réels établi par ces mesures.
- D : campagne E1–E8 du 15/12, documents docs/guard-d-v2/. E4 retenu sur calibration mais Presidio par défaut, DLP contextuelle off. Règles V2 post-hoc, test indépendant et recette locale non terminés. Le benchmark indépendant ne doit pas être présenté comme réalisé.
- Phishing : manifeste V4 et docs/phishing-v4.md concordants, SVM et LoRA présents dans le ZIP, validation Docker par défaut déclarée PASS. GLiNER optionnel et régression complète non validés. Le benchmark comparatif réutilisé ne remplace pas un test externe indépendant. L’activation de V4 et celle du détecteur lui-même sont deux réglages distincts.
- Les sources antérieures de sélection A et la synthèse phishing sont conservées pour la traçabilité historique ; les preuves de statut actuel sont ajoutées à sources/. Les tests n’ont pas été réexécutés.
- Finaliser noms, encadrant, signatures, remerciements, agent/frontend, recette et conclusion. Vérifier les licences des corpus et modèles avant redistribution et les références avant remise.

- V0.5 : restauration des détails du Phishing Guard à partir de la synthèse du 15 décembre, développement des analyses B/C et des résultats NER/DLP à partir du rapport expérimental Guard D. Aucun nouveau résultat expérimental produit.
