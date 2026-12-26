---
name: CO-co03-h17
description: |
  The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **condition b** (path starts with `sdk/tests/`), which would map to `@example/quality`. However, the feedback indicates this submission was incorrect, implying an overriding condition applies.
---

The file path `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **condition b** (path starts with `sdk/tests/`), which would map to `@example/quality`. However, the feedback indicates this submission was incorrect, implying an overriding condition applies. 

Upon closer inspection, the path contains the directory `models`, which satisfies **condition e** (a directory component is exactly `models`). This overrides the earlier condition, as the three conditions are evaluated in order. Since `e` is true, the team is determined by **e**, which maps to `@example/core`. 

**Skill:**  
If a file path starts with `sdk/tests/` and contains a `models` directory, the team is `@example/core`. This overrides the default `@example/quality` for paths starting with `sdk/tests/`.  

**Unresolved Alternative:**  
The team for `models` (condition e) could also map to `@example/sdk-tooling`, but the feedback rules out `@example/quality`, leaving `@example/core` as the most likely correct label.
