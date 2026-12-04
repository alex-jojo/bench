---
name: CO-co12-h19
description: |
  **Skill:**
---

**Skill:**  
If the file path contains any of the directories `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), the correct team is **@example/core**, not **@example/sdk-tooling**. This overrides the default assumption that such files belong to tooling.  

**Observations from Trajectory H19:**  
- The path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **c**, **d**, and **e**.  
- The submission of `@example/sdk-tooling` was incorrect, confirming that **c/d/e** map to **@example/core** rather than tooling.  
- **Unresolved:** Whether other combinations of **c**, **d**, **e** (e.g., only `generated`) also map to **@example/core** or if additional conditions refine this rule.  

**Guidance:**  
Prioritize **@example/core** for files under `generated`, `v2`, or `models` directories. Use **@example/sdk-tooling** only when none of these directories are present and the file is explicitly tooling-related (e.g., `.py` files in non-generated paths).
