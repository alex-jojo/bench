---
name: CO-co03-h10
description: |
  **Skill Induction:**
---

**Skill Induction:**

- **Observations from Trajectory H10:**  
  The path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies:  
  - `a` (directory immediately after `sdk/tests/` is `payments`).  
  - `b` (path starts with `sdk/tests/`).  
  - `c` (`generated` is a directory component).  
  - `e` (`models` is a directory component).  
  - `f` (filename ends with `.py`).  

  Despite satisfying `a` (which might suggest `@example/payments`), the correct label was `@example/core`. This implies that **`a` alone is not sufficient** to assign `@example/payments` in this context.  

- **Key Insight:**  
  The presence of `generated` and `models` directories (facts `c` and `e`) and the `.py` extension (fact `f`) likely triggered a **higher-priority condition** (e.g., `@example/sdk-tooling` or `@example/quality`), but the correct label was `@example/core`. This suggests that **none of the three ordered conditions were met**, and the default `@example/core` was used.  

- **Unresolved Alternatives:**  
  - It is unclear whether the conditions for `@example/sdk-tooling` or `@example/quality` were structured to override `a` in this case.  
  - The example does not confirm whether `a` is mapped to `@example/payments` or if it is excluded by other conditions.  

**Guidance for Future Cases:**  
If a path satisfies `a` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`) **but** also includes `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly overrides it. This aligns with the observed behavior in H10.  

**Instance-Specific Rule:**  
> For paths in `sdk/tests/payments/` with `generated`/`models` directories and `.py` files, **default to `@example/core`** unless a higher-priority condition explicitly applies.
