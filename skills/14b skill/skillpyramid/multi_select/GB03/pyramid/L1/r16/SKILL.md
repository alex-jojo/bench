---
name: multi-select-gb03-r16
description: |
  Provisional Skill for Gift Packing (Instance: profile-23) with conditional inclusion
---

# Provisional Skill for Gift Packing (Instance: profile-23)

## Purpose
Pack a gift box with specific items based on order attributes, using conditional logic for standard items and profile-specific rules for others.

## When to Use
Used when packing gifts for profile-23 customers, combining standard conditional inclusion with profile-specific item rules.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`, `member`, `first_order`
- Shelf items available for inclusion

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: standard conditional item inclusion]
2. Pack one unit of `a` (Tea), `b` (Cookies), and `d` (Tasting sample) based on profile-specific rules (observed when `birthday=true`, `member=true`, `first_order=true`, `courier=true`).

## Verification
- Confirm standard items (`c`, `e`, `f`) are included based on order attributes via the reused skill
- Confirm profile-specific items (`a`, `b`, `d`) are included under observed conditions

## Constraints / Guardrails
- Standard conditional logic handled by reused skill
- Profile-specific rules remain in this skill's workflow
- No guarantees for untested attribute combinations

## Output
A gift box containing items from both standard conditional inclusion and profile-specific rules
