---
name: CO-co01-h08
description: |
  Provisional ownership skill
---

## Provisional ownership skill

Use `@example/quality` for paths matching **H08**: a non-payments SDK test path with `v2`, `generated`, and `models` directories and a `.py` filename. H08 confirms that combination, not a rule that all tests or generated files belong to Quality.

Quality must be the first or second rule: with only the payments fact absent, at least two conditions are true. If Quality is second, the first rule failed because the module was not `payments`. Changing only the module to `payments` is untested: Quality could stay the owner if it is first, or lose to the earlier rule if it is second.
