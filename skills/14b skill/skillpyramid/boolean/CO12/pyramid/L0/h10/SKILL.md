---
name: CO-co12-h10
description: |
  **Skill:**
---

**Skill:**  
If the file path starts with `sdk/tests/`, assign the label `@example/sdk-tooling`.  

**Supporting Evidence:**  
Trajectory H10 confirms this rule: the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, and the correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Other paths under `sdk/tests/` (e.g., `sdk/tests/payments/...`) might also fall under `@example/sdk-tooling`, but this has not been tested.  
- Conditions involving `generated`, `v2`, or `models` (facts c, d, e) are not triggered here but remain valid for other cases.  

**Guidance:**  
Prioritize checking if the path starts with `sdk/tests/` first. If true, assign `@example/sdk-tooling` immediately.
