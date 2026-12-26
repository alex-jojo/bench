---
name: multi-select-gb05-r07
description: |
  Gift Packing Skill for Profile-01 with conditional item inclusion
---

# Gift Packing Skill for Profile-01

## Purpose
Pack items for Profile-01 orders, including standard gift items via conditional logic and profile-specific items.

## When to Use
When processing gift box packing for Profile-01 orders with known attribute flags.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `e` (Decorative ribbon), `f` (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: attribute checks | provides: standard gift item inclusion]
2. Pack `a` (Tea) and `b` (Cookies) according to Profile-01's unspecified rules
3. Seal the box when all required items are included

## Verification
- Confirm item `c` is present only when `birthday` is true (via reused skill)
- Confirm item `e` is present only when `gift_wrap` is true (via reused skill)
- Confirm item `f` is present only when `courier` is true (via reused skill)
- Confirm items `a` and `b` are included per Profile-01's unspecified rules

## Constraints / Guardrails
- This skill only handles items `a`, `b`, and profile-specific inclusions
- Standard items `c`, `e`, and `f` are managed by conditional-gift-item-inclusion
- No evidence rules out other items for this profile

## Output
A gift box containing `c` (if birthday=true), `e` (if gift_wrap=true), `f` (if courier=true) via conditional logic, and `a`/`b` based on Profile-01's unspecified rules
