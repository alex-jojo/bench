---
name: CO-co01-h14
description: |
  Provisional ownership skill
---

### Provisional ownership skill

For a Payments source `.py` file under `generated` with no `v2` or `models` directory, rule out `@example/quality` when the same path facts recur (H14). Do not assign `@example/payments` solely from the module name: Payments, SDK Tooling, and Core all remain possible for this pattern.

H14 does not tell us whether another condition matched first or the default applied. It also leaves Quality untested on other patterns, including tests, `v2`, and `models` paths.
