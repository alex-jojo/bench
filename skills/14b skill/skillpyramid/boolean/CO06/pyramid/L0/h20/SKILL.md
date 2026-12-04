---
name: CO-co06-h20
description: |
  Skill for Future Cases
---

### Skill for Future Cases
**Observation:** When a file path contains `models` and ends with `.py` (conditions e and f), but is not in the `payments` directory (condition a is false), the correct team is **@example/core**, not **@example/sdk-tooling**.

**Evidence from H20:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- Conditions:  
  - **a** (directory after `sdk/src/` is `payments`): ❌ `orders` ≠ `payments`  
  - **e** (directory `models` exists): ✅  
  - **f** (filename ends with `.py`): ✅  
- **Conclusion:** The file is in `sdk/src/` (not tests), contains `models`, and ends with `.py`, but is not in `payments`. This maps to **@example/core**, not **@example/sdk-tooling**.

**Unresolved Alternative:**  
If a file in `sdk/src/payments/models/` ends with `.py`, it might still be **@example/payments** (condition a), but this case does not apply here.

**Future Guidance:**  
- If a file is in `sdk/src/` and contains `models` + `.py`, but **not** in `payments`, label it **@example/core**.  
- Avoid assuming `models` + `.py` always maps to **@example/sdk-tooling**.
