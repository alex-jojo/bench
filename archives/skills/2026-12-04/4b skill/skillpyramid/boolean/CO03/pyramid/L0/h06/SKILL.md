---
name: CO-co03-h06
description: |
  The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). This triggers the team `@example/sdk-tooling`, as the presence of `generated` in the directory structure indicates the file belongs to the SDK tooling module.
---

The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` satisfies **condition c** (a directory component is exactly `generated`). This triggers the team `@example/sdk-tooling`, as the presence of `generated` in the directory structure indicates the file belongs to the SDK tooling module. 

**Skill:**  
If a file path contains a directory named `generated`, it belongs to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect because the `generated` directory explicitly maps to the SDK tooling team.  

**Unresolved Alternative:**  
If the `generated` directory is nested deeper (e.g., `sdk/src/orders/v1/generated/models/`), it still satisfies condition c, but the presence of `models` might conflict with condition e (if applicable). However, the current path only satisfies condition c.  

**Instance-Specific Guidance:**  
Prioritize condition c (generated) over other conditions unless `v2` or `models` are explicitly present. The default team (`@example/core`) applies only when none of the conditions are met.
