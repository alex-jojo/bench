---
name: CO-co07-h20
description: |
  Skill Induction
---

### Skill Induction

**Observation from Trajectory H20:**
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` triggered a correct label of `@example/core`.
- This path satisfies **condition a** (directory immediately after `sdk/tests/` is `payments`) but was assigned to `@example/core` instead of the expected `@example/payments`.

**Key Inference:**
- **Condition a** (directory is `payments` under `sdk/src/` or `sdk/tests/`) maps to `@example/core`, not `@example/payments`.
- **Condition b** (path starts with `sdk/tests/`) and **condition c/d/e** (contains `generated`, `v2`, or `models`) are not triggered in this case.
- The **default** (`@example/payments`) is overridden by the evaluation of **condition a** mapping to `@example/core`.

**Unresolved Alternatives:**
- The team assignment for `payments` directories under `sdk/tests/` (condition a) is ambiguous. It could be a special case for test files.
- No evidence yet confirms whether `@example/core` is the team for all `payments` directories or only for tests.

**Instance-Specific Guidance:**
- If a path satisfies **condition a** (directory is `payments` under `sdk/src/` or `sdk/tests/`), assign it to `@example/core`.
- Otherwise, follow the fallback logic: check for `generated`, `v2`, or `models` (conditions c/d/e), then use the default `@example/payments`.

**Provisional Skill (Markdown):**
```markdown
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a), assign to `@example/core`. Otherwise, if the path contains `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`. Default to `@example/payments`.
```
