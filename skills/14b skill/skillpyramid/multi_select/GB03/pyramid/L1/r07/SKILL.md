---
name: multi-select-gb03-r07
description: |
  Gift-Packing Skill for Profile-02 with conditional item inclusion
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack gift boxes for Profile-02 customers, applying conditional item inclusion rules for specific order attributes.

## When to Use
Used when packing gift boxes for Profile-02 customers, particularly when order attributes like `birthday`, `gift_wrap`, or `courier` are present.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Observed task state including reward feedback for prior actions.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules for birthday, gift_wrap, courier]
2. Pack exactly one unit of each required item as determined by the conditional-item-inclusion skill.
3. Do not pack items not specified by the conditional logic or additional rules.
4. Seal the box only when all required items are present and no unneeded items are included.

## Verification
- Confirm that item `c` (Birthday card) is included when `birthday` is true (via conditional-item-inclusion).
- Ensure no `c` is packed when `birthday` is false (via conditional-item-inclusion).
- Verify that item `e` (Decorative ribbon) is included when `gift_wrap` is true (via conditional-item-inclusion).
- Confirm item `f` (Extra cushioning pad) is included when `courier` is true (via conditional-item-inclusion).

## Constraints / Guardrails
- This skill only handles inclusion rules for `birthday`, `gift_wrap`, and `courier` via the conditional-item-inclusion skill.
- Items not specified by these attributes (a, b, d, x, y) are not included unless handled by other skills.
- The observed failure in R07 confirms that incorrect inclusion of `c` when `birthday` is false results in 0 reward.

## Output
A sealed gift box containing exactly one unit of each item required by the conditional-item-inclusion skill and no other items.
