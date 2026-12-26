---
name: CO-co08-h01
description: |
  The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.ts` is determined by the presence of the `v2` directory component (condition d). According to the rules, the first true condition (c, d, or e) dictates the team. Since `v2` is a directory component, condition d is true, mapping to the team `@example/core`. The user's submission of `@example/sdk-tooling` was incorrect, as the correct team is `@example/core`.
---

The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.ts` is determined by the presence of the `v2` directory component (condition d). According to the rules, the first true condition (c, d, or e) dictates the team. Since `v2` is a directory component, condition d is true, mapping to the team `@example/core`. The user's submission of `@example/sdk-tooling` was incorrect, as the correct team is `@example/core`.

**Skill:**  
If a file path contains a directory component exactly `v2`, the team is `@example/core`. If the path meets condition c (contains `generated`) or e (contains `models`), the team is `@example/sdk-tooling` or `@example/core`, respectively. If none of the conditions are met, the default team is `@example/core`.  
**Unresolved Alternative:**  
The default team for unmet conditions could also be `@example/quality` or `@example/payments`, but this requires further observations.
