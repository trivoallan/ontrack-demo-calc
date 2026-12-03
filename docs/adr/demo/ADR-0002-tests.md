---
adr: ADR-0002
title: Tests unitaires
status: accepted
revision: 1
supersedes: []
check: npx --no-install demo-check ADR-0002
instructions:
  - Every change to code comes with unit tests.
  - Configure the test command to fail when line coverage is below tests.coverage percent.
  - When tests.hook is pre-commit, commit a git pre-commit hook that runs the tests with coverage.
  - Never lower tests.coverage to make a change pass.
traits:
  tests:
    coverage: 90
    hook: pre-commit
---

# Tests unitaires

## Context

Un agent écrit vite du code qui a l'air juste. Sans seuil de couverture, rien
ne l'oblige à prouver qu'il l'est.

## Decision

Nous recommandons `coverage: 90` et `hook: pre-commit` : les tests et la
couverture tournent avant chaque commit, et la CI les relance. `ontrack check`
ne lance pas les tests : il vérifie que le seuil, le hook et les tests sont en
place.

## Consequences

Un changement sans test ne passe ni le hook ni la CI.
