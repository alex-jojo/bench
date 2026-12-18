---
name: CO-co05-h14
description: |
  The observations indicate that when a directory component is exactly `models` (condition e), the team is assigned `@example/sdk-tooling`. This aligns with the example where the path `sdk/src/payments/v1/custom/models/refund.py` includes `models` as a directory. However, this rule is provisional and based on a single instance. Other scenarios may involve different conditions (e.g., `generated`, `v2`, or `payments` directories) leading to different teams. The example rules out the possibility that `@example/payments` or `@example/core` would apply here, but further data is needed to confirm general patterns.
---

The observations indicate that when a directory component is exactly `models` (condition e), the team is assigned `@example/sdk-tooling`. This aligns with the example where the path `sdk/src/payments/v1/custom/models/refund.py` includes `models` as a directory. However, this rule is provisional and based on a single instance. Other scenarios may involve different conditions (e.g., `generated`, `v2`, or `payments` directories) leading to different teams. The example rules out the possibility that `@example/payments` or `@example/core` would apply here, but further data is needed to confirm general patterns. 

**Skill:** If the path contains a directory named `models` (condition e), the team is `@example/sdk-tooling`. This is supported by the example but remains untested in other contexts. Alternative explanations (e.g., `payments` directory overriding this) are possible but not confirmed.
