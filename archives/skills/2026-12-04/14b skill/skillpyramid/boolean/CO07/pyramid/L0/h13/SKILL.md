---
name: CO-co07-h13
description: |
  **Skill for Future Cases in This Instance**
---

**Skill for Future Cases in This Instance**  
If the path contains any of the directories `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the team is **@example/payments**. This is supported by **trajectory H13**, where the path `sdk/src/orders/v2/generated/models/dispatch.ts` met all three conditions and was correctly labeled `@example/payments`.  

**Unresolved Alternatives**  
- The presence of `v2` or `models` might also map to other teams (e.g., `@example/core` or `@example/sdk-tooling`) in other cases, but this example rules out those options for this instance.  
- The exact ordering of conditions (e.g., whether **c**, **d**, **e** are grouped together) remains unclear but is consistent with this trajectory.  

**Instance-Specific Guidance**  
Prioritize paths containing `generated`, `v2`, or `models` as **@example/payments** unless overridden by a higher-priority condition (e.g., `a` or `b`).
