---
name: CO-co09-h06
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
When a file's path includes the directory component `generated` (at any depth), it is owned by the **@example/sdk-tooling** team. This is supported by trajectory **H06**, where the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contained `generated` and was correctly labeled `@example/sdk-tooling`.

**Key Conditions:**  
- **c** (presence of `generated` directory) is the first true condition in the evaluation order for this case.  
- Other conditions (e.g., `a`, `b`, `d`, `e`, `f`) are either false or irrelevant to the team assignment in this context.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `d` or `e`) overriding this rule in different contexts.  
- The role of `v1` or `codecs` in the path remains untested for this task.  

**Guidance for Future Cases:**  
Assign `@example/sdk-tooling` if the path contains `generated` as a directory component. Prioritize this condition in evaluation order.
