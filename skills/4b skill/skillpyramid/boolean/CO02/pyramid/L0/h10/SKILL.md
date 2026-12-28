---
name: CO-co02-h10
description: |
  The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/core` was incorrect because condition b is explicitly met, overriding the default.
---

The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **condition b** (path starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/core` was incorrect because condition b is explicitly met, overriding the default. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If none of the conditions apply, use the default `@example/core`.  
**Unresolved Alternative:**  
The presence of `models` in the path (condition e) could also trigger `@example/sdk-tooling`, but condition b takes precedence.  
**Supporting Trajectory:** H10.
