---
name: CO-co03-h08
description: |
  The observations establish that paths starting with `sdk/src/payments/` (i.e., where the directory immediately after `sdk/src/` is `payments`) are consistently labeled `@example/payments`. This aligns with condition **a** taking precedence.
---

The observations establish that paths starting with `sdk/src/payments/` (i.e., where the directory immediately after `sdk/src/` is `payments`) are consistently labeled `@example/payments`. This aligns with condition **a** taking precedence. 

**Skill**: When a path begins with `sdk/src/payments/`, regardless of subsequent directories or file types, the team is `@example/payments`. 

**Unresolved Alternative**: If a path includes `generated` or `models` directories but does not start with `sdk/src/payments/`, it could still belong to `@example/sdk-tooling` or `@example/core`. However, the current trajectory does not test this scenario. 

**Guidance**: Prioritize condition **a** for paths under `sdk/src/payments/`. Use other conditions (e.g., `generated`, `models`, or `.py` files) only when **a** is not satisfied.
