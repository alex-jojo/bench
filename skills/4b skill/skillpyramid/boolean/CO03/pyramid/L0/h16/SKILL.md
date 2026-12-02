---
name: CO-co03-h16
description: |
  The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by the presence of the directory `generated` (condition **c**). Since the path includes `generated` at any depth, the team is assigned to `@example/payments`.
---

The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by the presence of the directory `generated` (condition **c**). Since the path includes `generated` at any depth, the team is assigned to `@example/payments`. 

**Skill:**  
If the file path contains a directory named `generated`, the team is `@example/payments`. This is based on the example where `generated` directly led to the correct label. However, this is an untested possibility, as the rules for `generated` are not explicitly defined in the task structure. Other possibilities (e.g., `v2`, `models`, or `sdk-tooling`) remain unresolved without further evidence. 

**Instance-specific guidance:**  
- **Condition c** (`generated`) maps to `@example/payments` in this case.  
- The presence of `v2` or `models` would require additional rules not provided in the task.  
- The filename ending in `.py` (condition **f**) does not override the team determination.  

**Unresolved alternatives:**  
- The mapping of `generated` to `@example/payments` may not hold in other cases.  
- The role of `v2` or `models` in team assignment remains unclear.
