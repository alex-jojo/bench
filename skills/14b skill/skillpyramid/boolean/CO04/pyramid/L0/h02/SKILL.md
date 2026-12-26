---
name: CO-co04-h02
description: |
  **Skill:**
---

**Skill:**  
When a file path does not meet any of the specific conditions (a-f), the default team is `@example/core`.  

**Observations from H02:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- Conditions a (payments directory), b (tests prefix), c (generated), d (v2), e (models), f (.py) all fail.  
- The incorrect submission `@example/quality` was ruled out by feedback.  

**Unresolved Alternatives:**  
- The default team could be `@example/core` or another label not explicitly tested.  
- No evidence yet links `orders` directories to specific teams beyond the default.  

**Future Guidance:**  
If a path fails all conditions (a-f), assign `@example/core` unless evidence suggests otherwise.
