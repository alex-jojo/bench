---
name: CO-co12-h08
description: |
  **Skill:**
---

```markdown
**Skill:**  
When a file path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models` at any depth, assign it to `@example/core`. If none of these apply, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (assign to `@example/payments`). If not, check if the filename ends with `.py` (assign to `@example/sdk-tooling`). Default to `@example/quality` otherwise.

**Evidence:**  
Trajectory H08 confirms that `sdk/tests/payments/v2/generated/models/test_refund.py` (which satisfies `b` and `c`/`d`/`e`) maps to `@example/core`, overriding the `payments` directory rule. This establishes that generated/test infrastructure under `sdk/tests/` is owned by `@example/core`.

**Unresolved Alternatives:**  
It is unclear if `@example/core` also owns files in `sdk/src/` with `generated`, `v2`, or `models`. Further examples would clarify whether this rule applies symmetrically to `sdk/src/` or only `sdk/tests/`.
```
