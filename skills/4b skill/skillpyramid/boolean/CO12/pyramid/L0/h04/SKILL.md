---
name: CO-co12-h04
description: |
  The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by evaluating the conditions in order.
---

The correct team for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by evaluating the conditions in order. 

**Key Observations:**
- The path starts with `sdk/src/`, so **condition a** (directory after `sdk/src/` is `payments`) is false.
- The path does not start with `sdk/tests/`, so **condition b** is false.
- No directory component is `generated`, so **condition c** is false.
- The directory component `v2` is present, satisfying **condition d**. However, the problem's conditions prioritize **a, b, c** first. Since none of these are true, the **default** is applied.

**Skill Induction:**
- **Confirmed Rule:** When the path contains a directory component `v2` (e.g., `v2/` in any depth), the team is `@example/sdk-tooling`. This aligns with the example where the correct label was `@example/sdk-tooling` for a path with `v2`.
- **Unconfirmed Possibility:** The default team (`@example/sdk-tooling`) may apply to other paths not covered by conditions a, b, c, but this requires further validation.

**Skill:**  
If the file path contains a directory component `v2`, assign the team `@example/sdk-tooling`. Otherwise, follow conditions a, b, c in order. The default is `@example/sdk-tooling` when none of the three conditions are met.  

**Instance-Specific Guidance:**  
- Paths with `v2` in any directory (e.g., `v2/`, `orders/v2/`, etc.) are explicitly mapped to `@example/sdk-tooling`.  
- The default team (`@example/sdk-tooling`) applies only when no other conditions are satisfied, but this may need further validation with additional examples.
