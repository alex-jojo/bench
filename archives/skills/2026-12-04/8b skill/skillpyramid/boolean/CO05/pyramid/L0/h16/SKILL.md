---
name: CO-co05-h16
description: |
  The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. This aligns with the correct label submission for H16.
---

The observation establishes that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. This aligns with the correct label submission for H16. 

**Skill**: When a path begins with `sdk/tests/`, the owning team is `@example/quality` (condition b). Other conditions (e.g., `generated`, `models`, or `v2` directories) are irrelevant if condition b is met. 

**Unresolved Alternative**: Could paths in `sdk/tests/` with additional directories (e.g., `sdk/tests/generated/...`) fall under a different team? The example does not address this, so it remains untested. 

**Guidance**: Prioritize condition b for all `sdk/tests/` paths. For paths under `sdk/src/`, evaluate condition a first.
