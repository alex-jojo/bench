---
name: CO-co07-h06
description: |
  The observations establish that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. This is supported by the example where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` was incorrectly labeled as `@example/payments`, confirming that `@example/quality` is the correct team for such paths. However, this rule does not rule out other possibilities for paths that meet multiple conditions, as conditions are evaluated in order.
---

The observations establish that paths starting with `sdk/tests/` (condition b) are assigned to `@example/quality`. This is supported by the example where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` was incorrectly labeled as `@example/payments`, confirming that `@example/quality` is the correct team for such paths. However, this rule does not rule out other possibilities for paths that meet multiple conditions, as conditions are evaluated in order. 

**Skill:**  
If a path starts with `sdk/tests/`, it belongs to `@example/quality`. This is inferred from the example where the correct team was ruled out as `@example/payments`, leaving `@example/quality` as the valid label. Unresolved: Other conditions (e.g., `generated` or `v2` directories) might overlap, but the priority of condition b ensures it overrides them.
