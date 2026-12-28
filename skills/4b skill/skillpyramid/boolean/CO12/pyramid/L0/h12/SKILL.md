---
name: CO-co12-h12
description: |
  The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying **condition b**. This directly maps to the team `@example/quality` based on the rules. The submitted label `@example/payments` was incorrect because the path does not contain a `payments` directory immediately after `sdk/tests/`.
---

The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` starts with `sdk/tests/`, satisfying **condition b**. This directly maps to the team `@example/quality` based on the rules. The submitted label `@example/payments` was incorrect because the path does not contain a `payments` directory immediately after `sdk/tests/`. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the feedback, which rules out `@example/payments` for this path. Other possibilities (e.g., `@example/core` or `@example/sdk-tooling`) depend on additional conditions not met here.  

**Unresolved Alternative:**  
If the path includes `generated`, `v2`, or `models` directories, the team might be `@example/sdk-tooling` or `@example/core`, but these conditions are not triggered here.
