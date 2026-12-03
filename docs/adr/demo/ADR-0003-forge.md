---
adr: ADR-0003
title: Forge et intégration continue
status: accepted
revision: 1
supersedes: []
check: npx --no-install demo-check ADR-0003
instructions:
  - Create the remote repository on forge.host, with forge.visibility, only when the user asks for it.
  - The CI workflow runs on every pull request and every push to main; it installs the dependencies, runs the tests with coverage as a step of its own, then runs `npx ontrack check`.
traits:
  forge:
    host: github
    visibility: public
    ci: github-actions
---

# Forge et intégration continue

## Context

Le hook de pré-commit ne protège que les postes où il est installé. Ce qui
arrive par la forge doit être vérifié aussi.

## Decision

Nous recommandons `host: github`, `visibility: private` et
`ci: github-actions`. La CI lance les tests avec couverture dans une étape à elle,
puis `ontrack check`, qui vérifie que les ADR acceptés sont bien appliqués.

## Consequences

Une PR qui fait baisser la couverture est refusée par la forge, quel que soit
le poste d'où elle vient.

## Décision prise

`forge.visibility: public` au lieu de `private`, la valeur recommandée : c'est
un dépôt de démo, il ne contient rien de confidentiel.
