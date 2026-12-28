---
name: CO-co02-h04
description: |
  The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). According to the rules, this maps to the team `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect because the path does not meet condition a (payments directory) or condition b (tests directory). The presence of `generated` in the path triggers condition c, which is explicitly tied to the `sdk-tooling` team.
---

The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). According to the rules, this maps to the team `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect because the path does not meet condition a (payments directory) or condition b (tests directory). The presence of `generated` in the path triggers condition c, which is explicitly tied to the `sdk-tooling` team. 

**Skill:**  
If a file path contains a directory named `generated`, the team is `@example/sdk-tooling`. This conclusion is based on the path's structure and the conditions outlined in the task. 

**Unresolved Alternative:**  
If the path contains `v2` (condition d) or `models` (condition e), the team might be `@example/core`, but these conditions are not triggered here. The presence of `generated` definitively assigns the team to `sdk-tooling`.
