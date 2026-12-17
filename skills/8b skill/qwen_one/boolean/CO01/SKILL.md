

Based on the analysis of the provided examples, the skill to determine the team ownership is as follows:

**Skill:**  
- **If the path starts with `sdk/tests/payments/` (b and a),** the team is `@example/payments`.  
- **If the path starts with `sdk/tests/` (b) and does not belong to `payments`,** the team is `@example/quality`.  
- **If the path is in `sdk/src/payments/` (a),** the team is `@example/payments`.  
- **If the path contains the directory `generated` (c),** the team is `@example/core`.  
- **Otherwise,** the team is `@example/core`.  

**Instance-Specific Guidance:**  
- Paths in `sdk/tests/payments/` are explicitly assigned to `@example/payments`, even if they contain `generated`.  
- Paths in `sdk/tests/` but not under `payments` (e.g., `orders`) are assigned to `@example/quality` unless they contain `generated`, which overrides to `@example/core`.  
- Paths in `sdk/src/payments/` (regardless of `generated`) are assigned to `@example/payments`.  
- Paths with `generated` in any directory (e.g., `sdk/src/orders/v2/generated/`) are assigned to `@example/core`, even if they are in `tests`.  

**Unresolved Alternatives:**  
- The presence of `test` in filenames (e.g., `test_dispatch.py`) does not consistently determine team ownership, as seen in `H05` (correct label `@example/core` despite being in `tests`).  
- Paths in `sdk/tests/` without `generated` or `test` in filenames (e.g., `H05`) may require additional criteria to distinguish between `@example/core` and `@example/quality`.  

This skill aligns with the majority of examples while accounting for exceptions like `H05`.