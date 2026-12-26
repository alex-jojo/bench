---
name: CO-co07-h02
description: |
  When the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by observation H02, where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` matched condition b and the correct label was `@example/quality`. While this example confirms the mapping, other cases with `sdk/tests/` might exist, but no evidence contradicts this rule.
---

When the path starts with `sdk/tests/`, the team is `@example/quality`. This is supported by observation H02, where the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` matched condition b and the correct label was `@example/quality`. While this example confirms the mapping, other cases with `sdk/tests/` might exist, but no evidence contradicts this rule. 

**Instance-specific guidance**: Prioritize condition b (path starts with `sdk/tests/`) as the primary rule for assigning `@example/quality`. Unresolved: Could there be exceptions where `sdk/tests/` paths belong to other teams? Not ruled out by this single observation.
