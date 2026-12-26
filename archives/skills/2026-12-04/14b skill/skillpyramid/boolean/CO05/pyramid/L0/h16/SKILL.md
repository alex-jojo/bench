---
name: CO-co05-h16
description: |
  Skill for File Ownership Assignment
---

```markdown
### Skill for File Ownership Assignment

**Observations from H16:**
- Path: `sdk/tests/orders/v1/generated/models/dispatch.test.ts`
- Submitted: `@example/quality` (correct)

**Rule Derivation:**
1. **Condition 1 (Payments Team):**  
   If the path starts with `sdk/src/` or `sdk/tests/` **and** the next directory is `payments`, assign to `@example/payments`.  
   *Evidence:* Not applicable here (next directory is `orders`, not `payments`).

2. **Condition 2 (Quality Team):**  
   If the path starts with `sdk/tests/` **and** contains `generated`, `v2`, or `models` in any directory, assign to `@example/quality`.  
   *Evidence:* Path starts with `sdk/tests/` (✓), and includes `generated` and `models` (✓). Matches H16's correct label.

3. **Condition 3 (SDK Tooling Team):**  
   If the file ends with `.py` **and** contains `generated`, `v2`, or `models` in any directory, assign to `@example/sdk-tooling`.  
   *Evidence:* File ends with `.test.ts` (✗), so this condition is not triggered.

**Default (Core Team):**  
Used if none of the above conditions apply.

**Unresolved Alternatives:**  
- Could `generated`/`models` in `sdk/src/` (not `tests/`) map to `@example/sdk-tooling`?  
  *Unconfirmed:* No explicit examples in feedback.  
- Could `.test.ts` files in `sdk/tests/` without `generated`/`models` map to `@example/core`?  
  *Unconfirmed:* No feedback to rule this out.

**Instance-Specific Guidance:**  
Prioritize `@example/quality` for `sdk/tests/` paths with `generated`/`models`/`v2`. Use `@example/sdk-tooling` only for `.py` files with those directories. Default to `@example/core` otherwise.
```
