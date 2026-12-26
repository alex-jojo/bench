---
name: multi-select-gb03-r04
description: |
  Provisional Skill for Gift Packing with Conditional Inclusion
---

# Provisional Skill for Gift Packing

## Purpose
Pack a gift box using conditional item inclusion rules for birthday, gift_wrap, and courier attributes, while addressing unresolved item requirements from profile-25.

## When to Use
Used when processing gift orders with attributes like `birthday`, `gift_wrap`, or `courier` that require conditional item inclusion (e.g., profile-25).

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Historical failure data from R04 (profile-25) indicating missing required items.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules for birthday, gift_wrap, courier]
2. Seal the box only when all required items (including those from the shared skill and explicitly confirmed rules) are present.

## Verification
- Confirm item `c` is included when `birthday` is true (as per R04's failure).
- Verify the reuse reference to `conditional-item-inclusion` correctly applies rules for `gift_wrap` (item `e`) and `courier` (item `f`).
- Ensure no unneeded items are included unless explicitly required by other rules.

## Constraints / Guardrails
- Rely on `conditional-item-inclusion` for core conditional logic; do not override its rules.
- Address unresolved item requirements (e.g., `a`, `b`, `f`) separately if not covered by the shared skill.
- Avoid assuming additional item requirements beyond observed failures and shared-skill rules.

## Output
A sealed gift box containing items from `conditional-item-inclusion` (based on `birthday`, `gift_wrap`, and `courier`), and no unneeded items.
