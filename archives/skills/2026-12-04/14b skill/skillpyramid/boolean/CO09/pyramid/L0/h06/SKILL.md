---
name: CO-co09-h06
description: |
  Skill Induction
---

### Skill Induction

**Observation:**  
Trajectory `H06` confirms that a file in `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is labeled `@example/sdk-tooling`. This path includes the directory `generated` (satisfying **c**) and ends in `.py` (satisfying **f**). The three conditions are evaluated in order, and **c AND f** (condition 3) is the first true match.

**Provisional Skill:**  
If a file path contains **`generated`**, **`v2`**, or **`models`** at any depth **AND** ends with `.py`, assign to **`@example/sdk-tooling`**. Otherwise, check:  
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (**a**) → `@example/payments`.  
2. If the path starts with `sdk/tests/` (**b**) → `@example/quality`.  
3. Default to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence yet rules out other combinations (e.g., `v2` + `.py` → `@example/sdk-tooling`).  
- No observations confirm or refute whether `models` alone (without `.py`) would trigger condition 3.  

**Instance-Specific Guidance:**  
Prioritize **c OR d OR e** combined with **f** for `@example/sdk-tooling`. Use **a** and **b** only if **c/d/e** and **f** are false.
