---
name: MX-mx01-h02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When an email reports a service failure (a) and the customer's business is affected (b), but a workaround is available (¬c), the priority is **P2**, not P0. The presence of a workaround invalidates the P0 condition (a ∧ b ∧ ¬c), even if a and b are true.  

**Supporting Evidence:**  
- **Observation H02** confirms a = true, b = true, and ¬c = true (workaround exists), yet the correct priority is not P0 (as per feedback).  
- This contradicts the initial assumption that (a ∧ b ∧ ¬c) → P0. Instead, the priority defaults to P2 via (a ∨ b).  

**Unresolved Alternatives:**  
- It’s unclear whether the original task structure had a typo (e.g., c was meant to be "workaround exists" instead of "no workaround").  
- The rule may implicitly require **no workaround** (c = true) to trigger P0, despite the explicit wording in the task.  

**Instance-Specific Guidance:**  
- Treat **c** as "no workaround is available" (true = no workaround; false = workaround exists).  
- If a workaround exists (¬c = true), even with a and b, prioritize **P2** unless a deadline (d), executive (e), or urgent request (f) is present.
