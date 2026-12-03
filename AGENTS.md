<!-- ontrack:begin -->
## Project instructions (ontrack)

When asked to review, rule on or supersede an ADR, run `npx ontrack review [adr]` and follow its output. When asked to record a new decision, run `npx ontrack decide` and follow its output.

### Langage de programmation (demo/ADR-0001-langage)

```yaml
languages:
  main: python
```

- Write all code in languages.main; do not add a second language.

### Tests unitaires (demo/ADR-0002-tests)

```yaml
tests:
  coverage: 90
  hook: pre-commit
```

- Every change to code comes with unit tests.
- Configure the test command to fail when line coverage is below tests.coverage percent.
- When tests.hook is pre-commit, commit a git pre-commit hook that runs the tests with coverage.
- Never lower tests.coverage to make a change pass.

### Forge et intégration continue (demo/ADR-0003-forge)

```yaml
forge:
  host: github
  visibility: public
  ci: github-actions
```

- Create the remote repository on forge.host, with forge.visibility, only when the user asks for it.
- The CI workflow runs on every pull request and every push to main; it installs the dependencies, runs the tests with coverage as a step of its own, then runs `npx ontrack check`.

<!-- ontrack:end -->
