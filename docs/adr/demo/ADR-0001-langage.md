---
adr: ADR-0001
title: Langage de programmation
status: proposed
revision: 1
supersedes: []
instructions:
  - Write all code in languages.main; do not add a second language.
traits:
  languages:
    main:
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
