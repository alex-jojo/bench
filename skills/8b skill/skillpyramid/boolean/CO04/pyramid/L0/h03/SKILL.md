---
name: CO-co04-h03
description: |
  **Skill:**
---

**Skill:**  
Observation H03 confirms that paths starting with `sdk/tests/` (condition **b**) are assigned to `@example/quality`. This establishes a direct mapping for condition **b**, but does not rule out alternative mappings for other conditions (e.g., **c**, **d**, **e**, or **f**) in different contexts. Further examples are required to validate the full condition-label relationship.  

**Instance-Specific Guidance:**  
- **Condition b** (`sdk/tests/`) is reliably linked to `@example/quality` based on H03.  
- **Unresolved alternatives:** The example does not address how conditions **a**, **c**, **d**, **e**, or **f** map to labels, leaving their assignments untested.  
- **Caveat:** A single observation cannot confirm universal rules; additional trajectories are needed for robust skill generalization.  

**Supporting Trajectory:**  
- **H03**: Path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (correct).
