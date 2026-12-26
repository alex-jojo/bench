---
name: CO-co07-h09
description: |
  The correct team for the file path `sdk/tests/payments/v1/generated/models/test_refund.py` is determined by the following reasoning:
---

The correct team for the file path `sdk/tests/payments/v1/generated/models/test_refund.py` is determined by the following reasoning:

1. **Condition a** applies: The path starts with `sdk/tests/`, and the directory immediately after is `payments`. This satisfies the first condition, which maps to `@example/payments`.

2. **Other conditions** (c, d, e) are not evaluated because condition a is the first true condition. The presence of `generated`, `v1`, and `models` in the path does not override the priority of condition a.

**Skill**:  
If a file path starts with `sdk/tests/` and the immediate next directory is `payments`, the team is `@example/payments`. This rules out other teams like `@example/sdk-tooling` or `@example/core` in this case. Unresolved alternatives include paths with `generated` or `models` directories, but they do not override condition a when it is satisfied.  

**Instance-specific guidance**:  
Always prioritize condition a first. If the path starts with `sdk/tests/` and contains `payments` as the next directory, the team is `@example/payments`.
