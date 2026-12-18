---
name: CO-co04-h06
description: |
  The observations establish that when a path starts with `sdk/tests/` (condition b), the team is `@example/sdk-tooling`. This is confirmed by the correct submission for H06, where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered condition b.
---

The observations establish that when a path starts with `sdk/tests/` (condition b), the team is `@example/sdk-tooling`. This is confirmed by the correct submission for H06, where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered condition b. 

**Skill**: If the path starts with `sdk/tests/`, the team is `@example/sdk-tooling`. This is supported by H06. However, if other conditions (e.g., `generated`, `v2`, or `models` directories) are present, they do not override condition b due to its higher priority. 

**Unresolved Alternative**: Could condition 3 (c/d/e) also map to `@example/sdk-tooling` in some cases? The example does not clarify this, so it remains untested.
