---
name: CO-co12-h01
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation from Trajectory H01:**  
When a file path contains `generated` (condition c) **and** ends with `.py` (condition f), **but does not** trigger the first two conditions (a or b), the default label `@example/core` is assigned. This implies that the third condition does **not** involve `(c OR d OR e) AND f` (which would trigger `@example/sdk-tooling`), but instead may involve **`generated` in combination with non-`.py` files** or other untested logic.

**Key Inference:**  
- **`@example/core`** is the fallback when none of the three conditions are met.  
- The presence of `generated` and `.py` in H01 does **not** trigger a specific team label, suggesting that the third condition may require **additional constraints** (e.g., `generated` **without** `.py` files, or other unobserved patterns).  
- **Unresolved alternative:** The third condition could involve `generated` files with non-Python extensions (e.g., `.json`, `.proto`) or other untested combinations of c, d, e, and f.  

**Instance-Specific Guidance:**  
- If a path includes `generated` **and** ends with `.py`, default to `@example/core` unless other conditions (a or b) apply.  
- Test whether the third condition involves `generated` **without** `.py` files to trigger `@example/sdk-tooling`.  

**Unresolved Ambiguity:**  
The exact logic for the third condition (e.g., `(c OR d OR e) AND NOT f`) remains unconfirmed. Further examples are needed to validate this hypothesis.
