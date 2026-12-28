---
name: CO-co02-h15
description: |
  The correct team for the file path `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` is determined by evaluating the conditions in order.
---

The correct team for the file path `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` is determined by evaluating the conditions in order. 

1. **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is false because the path starts with `sdk/tests/` and the next directory is `orders`, not `payments`.  
2. **Condition b** (path starts with `sdk/tests/`) is true. This matches the second condition, so the team is mapped to `@example/quality`.  

The filename ends with `.py` (condition f), but since condition b is true, the default is not used. The submitted label `@example/payments` was incorrect, confirming that the correct team is `@example/quality`.

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If none of the conditions are met, the default (`@example/core`) applies. Conditions like `v2` or `models` in the path (if true) map to `@example/sdk-tooling`, while `generated` or `payments` (if true) map to `@example/payments`.  

**Unresolved Alternative:**  
The mapping of condition b to `@example/quality` is inferred from the feedback, but the exact team for condition b could be ambiguous without explicit rules.
