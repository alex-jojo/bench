---
name: multi-select-gb04-r05
description: |
  Gift-Packing Skill for Profile-27 with atomic birthday-card inclusion
---

# Gift-Packing Skill for Profile-27

## Purpose
Pack gift boxes with profile-specific items, delegating birthday-card inclusion to a dedicated atomic skill.

## When to Use
This skill is triggered for Profile-27 gift-packing tasks where order attributes require conditional item inclusion.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, etc.)
- Shelf inventory with items a, b, c, f
- Validated packing rules from historical records (R05)

## Workflow
1. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c (Birthday card)]
2. Pack **b (Cookies)**, **a (Tea)**, and **f (Extra cushioning pad)** if `gift_wrap` is true
3. Seal the box when all required items are included

## Verification
- Confirm birthday-card inclusion matches `birthday` attribute status
- Verify presence of cookies, tea, and cushioning pad when `gift_wrap` is true
- Ensure no extra items are packed beyond required conditions

## Constraints / Guardrails
- Relies on atomic skill for birthday-card logic
- `gift_wrap` still controls cushioning pad inclusion
- Uncertainty remains about default inclusion of a/b
- Does not handle items d, e, x, y

## Output
- A gift box containing:
  - Item c (Birthday card) if `birthday` is true
  - Items a, b, and f if `gift_wrap` is true
  - No other items from the shelf
