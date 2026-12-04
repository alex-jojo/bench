---
name: CO-co08-h11
description: |
  Skill Induction for Path-to-Team Mapping
---

### Skill Induction for Path-to-Team Mapping

**Observation from H11:**  
The path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` was correctly labeled `@example/payments`. This path starts with `sdk/tests/` (condition **b**) and contains the directory `generated` (condition **c**). The presence of `generated` and the test context in `sdk/tests/` led to the `@example/payments` label.

**Key Inference:**  
When a path starts with `sdk/tests/` **and** contains a `generated` directory (or other test-related markers like `models`, `v2`, or `.py` files), it is mapped to `@example/payments`. This suggests that **generated/test files in the `sdk/tests/` hierarchy** are owned by the payments team, even if they do not explicitly reference `payments` in their path.

**Provisional Skill:**  
> If a path starts with `sdk/tests/` and includes `generated`, `v2`, `models`, or ends with `.py`, assign it to `@example/payments`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, also assign to `@example/payments`. Otherwise, default to `@example/core` or `@example/sdk-tooling` based on file type (`.py` files may lean toward `@example/sdk-tooling` if not in `sdk/tests/`).

**Unresolved Alternatives:**  
- The rule for `@example/quality` remains undefined in this example.  
- Files in `sdk/src/` with `generated` or `.py` may still require clarification on their team ownership.  
- No evidence yet links `models` or `v2` directories outside `sdk/tests/` to a specific team.
