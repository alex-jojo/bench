---
name: CO-co03-h14
description: |
  Skill: Path Ownership for Payments Module
---

### Skill: Path Ownership for Payments Module

**Observations from H14:**
- The path `sdk/src/payments/v1/generated/models/refund.ts` starts with `sdk/src/payments/`, satisfying **condition a** (directory after `sdk/src/` is `payments`).
- Despite containing `generated` and `models` directories (which would trigger **conditions c** and **e**), **condition a** takes precedence in the evaluation order.
- The correct label is **`@example/payments`**, not `@example/core` or other options.

**Rule:**
If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the **`@example/payments`** team owns it, regardless of deeper directories like `generated`, `models`, or `v2`.

**Unresolved Alternatives:**
- No evidence yet confirms whether `v2` or `generated` directories in non-`payments` paths affect ownership.
- Default team assignment remains undefined for paths not matching any condition.

**Instance-Specific Guidance:**
Prioritize **condition a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Later directories like `generated`, `models`, or `v2` do not override this.
