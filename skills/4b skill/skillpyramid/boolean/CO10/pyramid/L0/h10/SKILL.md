---
name: CO-co10-h10
description: |
  The file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (path starts with `sdk/tests/`) and **condition c** (directory component `generated`). However, **condition b is evaluated first** and overrides subsequent conditions. Since the path starts with `sdk/tests/`, the team is determined by **condition b**, which maps to `@example/quality`.
---

The file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (path starts with `sdk/tests/`) and **condition c** (directory component `generated`). However, **condition b is evaluated first** and overrides subsequent conditions. Since the path starts with `sdk/tests/`, the team is determined by **condition b**, which maps to `@example/quality`. 

**Skill:**  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. If no conditions apply, the default is `@example/core`.  

**Unresolved Alternative:**  
A file in `sdk/tests/` with `generated` or `v2` directories could also trigger condition c or d, but condition b takes precedence. The team for `sdk/tests/` is definitively `@example/quality`.  

**Instance-Specific Guidance:**  
Always prioritize **condition b** (path starts with `sdk/tests/`) over other conditions. The default (`@example/core`) applies only when none of the conditions are met.
