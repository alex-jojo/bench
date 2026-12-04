---
name: CO-co09-h03
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
If a path starts with `sdk/tests/` (Condition b), the correct team is **@example/quality**, not **@example/payments**. This is confirmed by the feedback in **H03**, where the path `sdk/tests/orders/v2/...` triggered Condition b (true) but the submitted label **@example/payments** (Condition a) was ruled out as incorrect.

**Rule:**  
- **Condition b** (path starts with `sdk/tests/`) maps to **@example/quality**.  
- **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) maps to **@example/payments**.  
- **Condition c, d, e, or f** (e.g., `generated`, `v2`, `models`, `.py`) would trigger other labels (e.g., **@example/sdk-tooling**, **@example/core**) if they appear in the path and are evaluated after the first true condition.  

**Unresolved Alternatives:**  
- The exact mapping of Condition c, d, e, or f to labels is not fully established by this example.  
- The default label (**@example/core**) is only used if all conditions (a, b, and others) are false.  

**Example Application:**  
For `sdk/tests/orders/v2/...`, **Condition b** is true → label is **@example/quality**.  
For `sdk/src/payments/...`, **Condition a** is true → label is **@example/payments**.  

**Cited Trajectory:**  
- **H03** confirms that **Condition b** (not a) governs paths starting with `sdk/tests/`.
