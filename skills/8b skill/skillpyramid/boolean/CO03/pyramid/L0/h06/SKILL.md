---
name: CO-co03-h06
description: |
  Skill Induction
---

The observation indicates that the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` meets condition **c** (a directory component is `generated`), but the submitted label `@example/quality` was marked as incorrect. This rules out the possibility that condition **c** maps to `@example/quality`. 

### Skill Induction
**Provisional Skill:**  
If a file path contains the directory `generated`, it does not belong to the `@example/quality` team. The correct team must be determined by evaluating other conditions (e.g., `a`, `b`, or `d`) or relying on the default. 

**Unresolved Alternative:**  
The mapping of conditions to teams is not fully clear. While condition **c** (presence of `generated`) was incorrectly associated with `@example/quality`, the true team could be `@example/sdk-tooling` or `@example/core`, depending on additional rules. Further observations are needed to confirm this. 

**Guidance:**  
When encountering a path with `generated` in its directory structure, prioritize checking other conditions (e.g., `a`, `b`, or `d`) before defaulting to `@example/core`. This example highlights the importance of verifying all conditions in order and avoiding assumptions about condition-to-team mappings. 

**Trajectory ID:** H06
