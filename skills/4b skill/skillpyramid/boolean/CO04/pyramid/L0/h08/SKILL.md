---
name: CO-co04-h08
description: |
  The file path `sdk/tests/orders/v1/generated/models/test_dispatch.py` satisfies **condition b** (starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/sdk-tooling` is incorrect because condition b takes precedence over other conditions.
---

The file path `sdk/tests/orders/v1/generated/models/test_dispatch.py` satisfies **condition b** (starts with `sdk/tests/`), which maps to the team `@example/quality`. The submitted label `@example/sdk-tooling` is incorrect because condition b takes precedence over other conditions. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If no condition applies, the default is `@example/core`. Conditions like `generated` or `v2` only override if earlier conditions (like `sdk/tests/`) are false.  

**Unresolved Alternative:**  
A file in `sdk/tests/` could also fall under `@example/sdk-tooling` if it contains generated code, but the presence of `sdk/tests/` in the path prioritizes `@example/quality`.  

**Instance Guidance:**  
Check if the path starts with `sdk/tests/` first. If yes, assign `@example/quality`. Otherwise, evaluate other conditions.
