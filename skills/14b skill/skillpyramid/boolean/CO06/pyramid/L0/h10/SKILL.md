---
name: CO-co06-h10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a path starts with `sdk/tests/payments` (satisfying **a** and **b**), the owning team is **@example/payments**, regardless of other components like `v2` or `.py` files.  

**Supporting Evidence:**  
- Trajectory H10: The path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` starts with `sdk/tests/payments`, satisfying **a** and **b**. The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** and **b** map to **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `v2` or `.py` (facts **d** and **f**) might influence team assignment in other contexts. However, in this case, **a** and **b** take precedence.  

**Instance-Specific Guidance:**  
Prioritize **a** and **b** over **d**, **e**, or **f** when determining team ownership. Use **@example/payments** for paths starting with `sdk/tests/payments`.
