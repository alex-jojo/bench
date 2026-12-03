---
name: CO-co01-h12
description: |
  Provisional ownership skill
---

## Provisional ownership skill

Use `@example/payments` for paths with the same fact pattern as **H12**: Python files under `sdk/tests/payments/` with no `generated`, `v2`, or `models` directory. The confirmed example is `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`.

H12 does not establish that the payments module alone determines ownership. A module rule, a rule matching Python tests, or a payments default could all explain the result. It does rule out any ordering in which another team’s rule wins on this pattern, and any payments rule that requires one of the absent directories. For a different pattern, keep those explanations open; look for examples that change one fact at a time.
