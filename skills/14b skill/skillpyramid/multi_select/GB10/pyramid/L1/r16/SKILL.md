---
name: multi-select-gb10-r16
description: |
  Provisional Skill for Gift Box Packing with Delegated Birthday/Courier Rules
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on order attributes, delegating birthday card and cushioning pad rules to a shared atomic skill.

## When to Use
- When processing gift box packing tasks with unspecified or partial rules
- When `birthday` or `courier` attributes require conditional item inclusion

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `courier` (boolean), `first_order` (boolean), `member` (boolean), `gift_wrap` (boolean)
- Shelf items: `a` (Tea), `b` (Cookies), `d` (Tasting sample), `e` (Ribbon), `x` (Sticker), `y` (Coaster)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: `birthday` or `courier` attributes are true | provides: conditional packing of `c` and `f`]
2. Pack items `a` (Tea), `b` (Cookies), `d` (Tasting sample) based on remaining order attributes (e.g., `first_order`, `member`, `gift_wrap`) using provisional logic.
3. Seal the box only when it contains **exactly one unit of every required item** (no extras, no missing items).

## Verification
- Confirm presence of `c` in box when `birthday` is true via reused skill
- Confirm presence of `f` in box when `courier` is true via reused skill
- Validate other items (`a`, `b`, `d`) against provisional rules
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Reused skill only handles `c` and `f`; other items require separate validation
- Provisional rules for `a`, `b`, `d` remain unverified and may require additional episodes
- Task success depends on full compliance with all packing rules

## Output
- Verified box containing required items based on order attributes
- Task success status reflecting compliance with all packing rules
