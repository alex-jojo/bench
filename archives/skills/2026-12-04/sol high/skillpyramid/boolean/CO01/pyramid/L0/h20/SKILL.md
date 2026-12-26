---
name: CO-co01-h20
description: |
  Ownership skill: generated order tests
---

## Ownership skill: generated order tests

Use **H20** as a negative anchor. It rules out `@example/sdk-tooling` for `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` and paths with the same pattern of facts: a generated Python test outside the payments module, with neither a `v2` nor a `models` directory. The correct owner is still unknown.

Don’t use `generated` as an automatic tooling override, or infer that generated files never belong to tooling. In H20, a tooling condition could have failed an additional requirement or been preempted by an earlier condition. A non-tooling default is also possible. The observation does not distinguish these explanations.
