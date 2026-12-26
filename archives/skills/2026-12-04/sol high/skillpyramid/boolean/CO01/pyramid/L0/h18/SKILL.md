---
name: CO-co01-h18
description: |
  Provisional ownership skill
---

## Provisional ownership skill

For a Python file in the `payments` source module under `v2`, with neither a `generated` nor a `models` directory, rule out `@example/sdk-tooling` for that exact profile (H18). The owner is still unknown: a different condition may have matched first, or the default may have applied.

Do not extend this exclusion to other payments or `v2` files. In particular, test paths, generated paths, and model paths remain untested.
