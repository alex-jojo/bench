---
name: HT-ht01-h04
description: |
  Provisional hotel-selection skill
---

## Provisional hotel-selection skill

- **Confirmed (H04):** Choose **Hechuan Hotel** when `a, c, e, f` are true and `b, d` are false. The other hotels are ruled out for this exact pattern.
- **Ruled out by H04:** Hechuan cannot be the default. Each false condition needs a false fact of its own, so `b` and `d` cannot make all three conditions false. Neither `b` nor `d` can be required for Hechuan, though either could appear in an OR branch.
- **Still unresolved:** Hechuan could be first, second, or third. For example, `a AND f` could select it before or after the false conditions `b AND c` and `d AND e`. On a different fact pattern, keep all rules consistent with H04 in play; the observation does not establish which facts trigger Hechuan or which hotel is the default.
