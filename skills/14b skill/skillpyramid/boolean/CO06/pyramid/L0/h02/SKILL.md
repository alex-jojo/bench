---
name: CO-co06-h02
description: |
  **Skill:**
---

**Skill:**  
If a file path contains `generated`, `v2`, and ends with `.py`, assign it to `@example/sdk-tooling`, not `@example/payments`. This overrides the `payments` team rule when the directory after `sdk/src/` is not `payments`.  

**Observations:**  
- Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` satisfies `generated` (c), `v2` (d), and `.py` (f).  
- Condition `a` (directory after `sdk/src/` is `payments`) is false.  
- The correct team is determined by the first true condition, which here is `c AND d AND f`, mapping to `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- No evidence rules out other combinations of conditions (e.g., `models` and `.py` for `@example/core`).  
- Feedback only confirms that `@example/payments` is incorrect for this case.  

**Cite:** Trajectory H02.
