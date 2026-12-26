---
name: HT-ht01-h20
description: |
  Provisional hotel-selection skill
---

## Provisional hotel-selection skill

Choose **Hechuan Hotel** when `c`, `d`, and `e` are true and `a`, `b`, and `f` are false. **H20** confirms this exact profile and rules out the other hotels for it.

For a different profile, don’t assume that any one of `c`, `d`, or `e` is sufficient or necessary. H20 fits a single trigger such as `c`, a combined trigger such as `c AND d`, or Hechuan as the default if all three conditions were false. A Hechuan condition that requires `a`, `b`, or `f` to be true could not have fired in H20, but those facts could still affect the choice on other trips. The condition order remains unresolved.
