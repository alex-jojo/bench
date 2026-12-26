---
name: CO-co12-h20
description: |
  **Skill:**
---

**Skill:**  
When a file path starts with `sdk/tests/` (condition **b**) and contains a `generated` directory (condition **c**), the correct team is **@example/quality**, not **@example/sdk-tooling**. This is inferred from the incorrect submission in **H20**, where the path `sdk/tests/orders/v1/generated/...` satisfied **b** and **c**, but **@example/sdk-tooling** was ruled out by feedback.  

**Unresolved Alternatives:**  
- Could **@example/core** also apply if `generated` directories are part of infrastructure?  
- No evidence yet to distinguish **@example/quality** vs. **@example/core** for `generated` in tests.  

**Instance-Specific Guidance:**  
- Prioritize **@example/quality** for `sdk/tests/` paths with `generated`.  
- Re-evaluate if `v2` (condition **d**) or `models` (condition **e**) appear in the path.
