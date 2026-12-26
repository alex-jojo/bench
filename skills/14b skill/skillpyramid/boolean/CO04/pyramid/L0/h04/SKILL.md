---
name: CO-co04-h04
description: |
  **Skill:**
---

**Skill:**  
If a file path contains `generated`, `v2`, or `models` at any depth, assign to **@example/sdk-tooling**. Otherwise, check if it starts with `sdk/tests/` (assign to **@example/quality**) or falls under `sdk/src/payments/` (assign to **@example/payments**). Default to **@example/core** if none apply.  

**Evidence:**  
- Trajectory H04 shows a path with `generated`, `v2`, and `models`, which was incorrectly labeled **@example/quality**. Correct label is **@example/sdk-tooling**.  
- Unresolved: No explicit rules for `sdk/src/` paths outside `payments` or `tests`.  

**Unresolved Alternatives:**  
- Could `sdk/src/` paths with `orders` or other modules fall under **@example/core**?  
- Does `@example/sdk-tooling` apply only to generated code or also to non-generated code in `v2`/`models`?
