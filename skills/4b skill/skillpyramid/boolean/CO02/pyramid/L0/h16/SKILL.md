---
name: CO-co02-h16
description: |
  The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` triggers **condition c** (a directory component is `generated`). This matches the `generated` directory in the path, making it the first true condition. According to the mapping of conditions to teams, **condition c** corresponds to `@example/sdk-tooling`. The submitted label `@example/core` was incorrect, confirming that the correct team is `@example/sdk-tooling`.
---

The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` triggers **condition c** (a directory component is `generated`). This matches the `generated` directory in the path, making it the first true condition. According to the mapping of conditions to teams, **condition c** corresponds to `@example/sdk-tooling`. The submitted label `@example/core` was incorrect, confirming that the correct team is `@example/sdk-tooling`.

**Skill:**  
If a file path contains a directory named `generated`, the team is `@example/sdk-tooling`.  
**Unresolved Alternative:**  
If the path contains `v2` or `models` (conditions d/e), the team might be `@example/core` or `@example/quality`, but these are not triggered here.  
**Supporting Trajectory:** H16.
