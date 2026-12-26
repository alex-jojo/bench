---
name: CO-co02-h08
description: |
  Skill for File Path to Team Mapping
---

### Skill for File Path to Team Mapping

**Observation:**  
Paths starting with `sdk/tests/` are assigned to `@example/quality`. This is confirmed by the correct submission in trajectory `H08`, where the path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` matched condition **b** (path starts with `sdk/tests/`) and was labeled `@example/quality`.

**Provisional Rule:**  
- **Condition 2:** If the path starts with `sdk/tests/`, assign to `@example/quality`.  
- **Condition 1:** If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
- **Condition 3:** If any directory in the path contains `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.  
- **Default:** Assign to `@example/core` if none of the above apply.  

**Unresolved Alternatives:**  
- The order of conditions (e.g., whether `generated`, `v2`, or `models` override `sdk/tests/` paths) is not tested in this example.  
- No evidence yet confirms how `@example/core` is triggered.  

**Supporting Trajectory:**  
- `H08` confirms `sdk/tests/` → `@example/quality`.
