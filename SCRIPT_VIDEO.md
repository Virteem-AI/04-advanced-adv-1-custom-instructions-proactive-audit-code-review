# Script vidéo - ADV-1

## Alignement avec `New_training_content.md`

"Il n'y a pas de `Script —` unique qui corresponde exactement à ce Hands On. Le script combine plusieurs sections du module avancé : proactive analysis, compliance with internal standards, Copilot Code Review et advanced code review practices."

"Le lien le plus direct avec les scripts existants est `Script — Copilot Code Review for QA`, qui explique comment demander une review, personnaliser les instructions et classifier les retours. Ici, on élargit ce concept à l'industrialisation projet."

## Concept couvert

"Ce Hands On couvre l'industrialisation de l'usage de Copilot. Jusqu'ici, nous avons utilisé l'IA pour rédiger, concevoir, tester ou développer. Ici, l'objectif est de rendre ces pratiques répétables au niveau d'une équipe ou d'un projet."

"Le premier concept est celui des custom instructions. Elles permettent de donner à Copilot un contexte permanent : conventions de nommage, règles de sécurité, style de tests, limites architecturales."

"Le deuxième concept est celui des prompts réutilisables. Un bon prompt d'audit sécurité ou qualité peut être standardisé, partagé et réutilisé par toute l'équipe."

"Le troisième concept est la revue de code assistée. Copilot Code Review peut détecter des problèmes mécaniques ou récurrents, mais la review humaine reste indispensable pour juger le contexte métier, l'architecture et les décisions produit."

"L'enjeu pédagogique est de passer d'une utilisation opportuniste à une utilisation gouvernée. Une équipe qui utilise Copilot sans standards obtient des résultats variables. Une équipe qui formalise ses instructions, ses prompts et ses critères de review obtient un usage plus cohérent."

"Ce Hands On introduit aussi l'idée de boucle d'amélioration continue. Les standards ne sont pas écrits une fois pour toutes. Ils évoluent avec les retours de code review, les audits, les incidents, les problèmes de maintenabilité et les pratiques de l'équipe."

## Mise en situation

"Le repo fourni est volontairement simple, mais il contient plusieurs signaux intéressants : nommage incohérent, validation insuffisante, endpoint debug exposant une valeur sensible fictive, `debug=True` et tests minimaux."

"Ces problèmes permettent de montrer comment des instructions et des prompts bien conçus aident Copilot à produire une analyse plus ciblée."

"À l'écran, montrez `app.py`. Ne présentez pas tout comme une liste de bugs à corriger immédiatement. Présentez-le comme une codebase à auditer : quels standards devrait-elle respecter ? quels risques veut-on détecter ? quels critères de review veut-on automatiser ?"

"Montrez ensuite `test_app.py`. Expliquez que les tests passent probablement, mais que cela ne suffit pas à prouver la qualité globale. Un code peut être testé et contenir quand même des problèmes de sécurité, de naming ou de gouvernance."

## Démonstration du début

"Je commence par demander à Copilot de proposer des standards pour un projet Python/Flask : naming, fonctions, gestion d'erreurs, sécurité et tests."

"Ensuite, je transforme ces standards en `.github/copilot-instructions.md`, puis je crée deux prompts : un pour l'audit sécurité et un pour l'audit qualité. Je les utilise pour analyser le repo fourni."

"Pendant la démonstration, montrez la différence entre une règle vague et une règle actionnable. Par exemple, 'write clean code' est trop vague. 'Use snake_case for Python functions and validate request JSON before using it' est actionnable."

"Pour les prompts d'audit, montrez qu'ils doivent préciser les catégories à vérifier : hardcoded secrets, debug mode, missing input validation, naming conventions, missing tests, maintainability issues."

"Ensuite, lancez l'audit avec Copilot et montrez comment transformer les résultats en `audit-report.md`. L'objectif n'est pas seulement de corriger, mais de produire une trace partageable."

"Si vous avez un repository GitHub disponible, expliquez la suite : ouvrir une PR, demander Copilot Code Review, lire ses commentaires, puis comparer avec une review humaine."

## Consignes pour l'exercice

"Vous devez créer les instructions projet, créer les prompts réutilisables, puis produire un `audit-report.md`. Si vous avez un repository GitHub disponible, vous pouvez aller plus loin : ouvrir une PR, déclencher Copilot Code Review, puis comparer ses retours avec votre review humaine."

"La conclusion attendue est importante : l'IA peut automatiser une partie de la gouvernance, mais elle ne remplace pas la responsabilité de l'équipe."

## Erreurs fréquentes à mentionner

"Première erreur : écrire des instructions trop générales. Copilot a besoin de règles concrètes et vérifiables."

"Deuxième erreur : confondre audit et correction automatique. L'audit sert d'abord à comprendre et prioriser."

"Troisième erreur : croire que Copilot Code Review remplace l'approbation humaine. Il complète la review, mais ne juge pas le contexte métier complet."

## Conclusion

"Ce Hands On montre comment passer d'un usage individuel de l'IA à une pratique d'équipe. Les custom instructions, les prompts réutilisables et les audits permettent de standardiser l'assistance IA."

"Le réflexe à retenir : si une règle est importante pour l'équipe, elle ne doit pas rester dans la tête d'une personne. Elle doit être écrite, partagée et intégrée dans le contexte de l'agent."
