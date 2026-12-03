---
name: CO-co01-h03
description: |
  Provisional ownership skill
---

## Provisional ownership skill

For a path with H03’s signature—a Payments test under `v2` and `generated`, with no `models` directory and a non-Python filename—rule out `@example/core`. H03 leaves `@example/payments`, `@example/quality`, and `@example/sdk-tooling` possible; it confirms none of them.

H03 must match a condition rather than fall through to the default: only two facts are false, and making all three disjoint conditions false would require at least three. Which condition wins is unresolved. A Payments-and-tests condition could win if it comes first, or a generated-and-v2 condition could win if it comes first. Don’t infer precedence or extend the Core exclusion to other signatures without more evidence.
