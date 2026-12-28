---
name: CO-co04-h05
description: |
  The correct team for the file path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` is determined by the following logic:
---

The correct team for the file path `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` is determined by the following logic:

1. **Condition a** is satisfied: The path starts with `sdk/tests/`, and the immediate next directory is `payments`. This directly maps to the `payments` module, triggering the `@example/payments` label.  
2. **Condition b** (path starts with `sdk/tests/`) is also true, but since condition a is evaluated first and is true, it overrides the subsequent checks.  
3. **Conditions c, d, e** (directories like `generated`, `v2`, or `models`) are not the primary determinants here, as condition a already resolves the team.  

**Skill**:  
If the file path starts with `sdk/tests/` and the immediate next directory is `payments`, the team is `@example/payments`. This is confirmed by the correct feedback for the given path.  

**Unresolved Alternatives**:  
- If the path includes `v2` or other directories (e.g., `generated/models`), further conditions (c, d, e) might apply, but they are not triggered in this case.  
- The filename ending in `.py` (condition f) is irrelevant here, as the file ends in `.test.ts`.  

**Instance-Specific Guidance**:  
Prioritize condition a first. If `payments` is present immediately after `sdk/tests/`, the team is `@example/payments`. Otherwise, evaluate subsequent conditions.
