---
name: CO-co04-h02
description: |
  The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the specified conditions for team assignment. None of the conditions (a-f) are satisfied, so the default team `@example/core` is applied.
---

The file path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` does not meet any of the specified conditions for team assignment. None of the conditions (a-f) are satisfied, so the default team `@example/core` is applied. 

**Skill:**  
The correct team is determined by the default label when none of the specified conditions (a-f) are met. The filename ending in `.ts` and the absence of `payments`, `generated`, `v2`, or `models` directories in the path rule out other teams. 

**Unresolved Alternative:**  
If the path were to include `payments` as an immediate subdirectory of `sdk/src/` or `sdk/tests/`, the team would be `@example/payments`. However, this is not the case here.
