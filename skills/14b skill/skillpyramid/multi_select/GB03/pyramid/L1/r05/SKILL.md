---
name: multi-select-gb03-r05
description: |
  Provisional Gift-Packing Skill with Conditional Reuse
---

# Provisional Gift-Packing Skill with Conditional Reuse

## Purpose
Pack gift boxes with items based on order attributes, reusing conditional logic for core dependencies while retaining provisional rules for unverified scenarios.

## When to Use
Used during gift packing when order attributes like `birthday`, `gift_wrap`, `first_order` are present and require specific item inclusions.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `first_order`.
- Shelf items available for inclusion.
- Reuse reference to [reuse skill: conditional-item-inclusion | when: order attributes | provides: core conditional inclusions].

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional item inclusion logic]
2. If `first_order` is true, include `d` (Tasting sample), `b` (Cookies), and `a` (Tea) as provisional items (unverified dependency).
3. Seal the box after all required items are packed.

## Verification
- Confirm that item `c` is included when `birthday` is true via the reused conditional logic.
- Confirm that item `e` is included when `gift_wrap` is true via the reused conditional logic.
- Confirm that `d`, `b`, and `a` are included when `first_order` is true (provisional, unverified).
- Ensure no other items are included unless explicitly required.

## Constraints / Guardrails
- The conditional-item-inclusion skill handles `birthday`, `gift_wrap`, and `courier` dependencies.
- The `first_order`-related items (`d`, `b`, `a`) remain unverified and are included provisionally.
- No other attributes (`member`, `courier`) are handled in this skill.

## Output
A gift box containing:
- `c` (Birthday card) if `birthday` is true
- `e` (Decorative ribbon) if `gift_wrap` is true
- `d`, `b`, `a` if `first_order` is true (provisional)
