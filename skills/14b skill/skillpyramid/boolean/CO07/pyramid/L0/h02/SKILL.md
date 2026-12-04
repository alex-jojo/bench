---
name: CO-co07-h02
description: |
  Skill for Path-to-Team Mapping
---

### Skill for Path-to-Team Mapping

**Observation**: When a file path starts with `sdk/tests/`, it is assigned to `@example/quality`.  

**Evidence**:  
- Trajectory H02: Path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` starts with `sdk/tests/`, and the correct label was `@example/quality`.  
- No other conditions (e.g., `generated`, `v2`, `models`, or `payments`) were triggered in this case.  

**Rule**:  
If a path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`.  

**Unresolved Alternatives**:  
- Could paths in `sdk/tests/` with nested `payments` directories (e.g., `sdk/tests/payments/...`) override this rule? (Not tested in this example.)  
- Does the presence of `.py` (condition **f**) or other markers (e.g., `generated`, `models`) affect this mapping? (No evidence in this case.)  

**Future Guidance**:  
Prioritize condition **b** (paths starting with `sdk/tests/`) for `@example/quality`. If conflicting conditions arise, evaluate their order of precedence.
