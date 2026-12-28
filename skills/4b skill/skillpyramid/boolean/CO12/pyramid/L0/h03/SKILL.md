---
name: CO-co12-h03
description: |
  The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` meets **condition c** (a directory component is exactly `generated`). Since this is the first true condition in the ordered checks, the team is determined by this rule.
---

The file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` meets **condition c** (a directory component is exactly `generated`). Since this is the first true condition in the ordered checks, the team is determined by this rule. 

**Skill:**  
If the path contains a directory named `generated`, the team is `@example/sdk-tooling`.  

**Unresolved Alternative:**  
If the `generated` directory is not the first matching condition, the team could be `@example/core`, but this case explicitly satisfies `c`.  

**Supporting Trajectory:**  
H03 (path contains `generated` → team is `@example/sdk-tooling`).
