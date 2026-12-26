---
name: CO-co04-h10
description: |
  Skill: Determining Team Ownership Based on File Path
---

### Skill: Determining Team Ownership Based on File Path

**Observations from Trajectory H10:**
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` is labeled `@example/payments` and confirmed correct.
- **Key condition met**: The directory immediately after `sdk/tests/` is `payments` (satisfies **a**).
- **Irrelevant components**: Deeper directories like `v1`, `custom`, `models` do not override the team assignment (per rule a).

**Guidance for Future Cases:**
- If a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` **regardless of deeper directories**.
- **Unresolved alternatives**: Paths involving `generated`, `v2`, or `models` (conditions c, d, e) may require further checks if **a** is false, but **a** takes precedence.

**Example Rule Application:**
- Path: `sdk/tests/payments/models/file.py` → `@example/payments` (a is true).
- Path: `sdk/src/payments/v2/generated/file.py` → `@example/payments` (a is true, even with `v2` and `generated`).
