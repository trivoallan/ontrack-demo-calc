---
adr: ADR-0001
title: Langage de programmation
status: accepted
revision: 1
supersedes: []
instructions:
  - Write all code in languages.main; do not add a second language.
traits:
  languages:
    main: python
---

# Langage de programmation

## Context

Sans langage écrit, un agent choisit celui du dernier exemple qu'il a lu, et
un même dépôt finit en deux langages.

## Decision

La track ne recommande pas de langage : c'est le choix de l'équipe, selon ce
qu'elle sait maintenir. Valeurs possibles : `typescript` ou `python`.

## Consequences

Tout le code du dépôt est écrit dans un seul langage.

## Décision prise

`languages.main: python`. La track ne recommande aucun langage, et au moment de cette décision le dépôt ne contenait aucun code à observer : la valeur est le choix de l'équipe.
