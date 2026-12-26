---
name: multi-select-gb11-r11
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true (confirmed by R11).
- **b (Cookies)**: Required when `gift_wrap` is true (confirmed by R11).
- **c (Birthday card)**: Required when `birthday` is true (confirmed by R11).
- **d (Tasting sample)**: Never required (no evidence in R11).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R11).
- **f (Extra cushioning pad)**: Not required (R11 did not include it).
- **x (Brand sticker)**: Never required (no evidence in R11).
- **y (Coaster)**: Never required (no evidence in R11).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, and `e` if `gift_wrap` is true and `birthday` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **Items a (Tea) and b (Cookies)**: Their inclusion is untested. While they were packed in R11, the policy requires items to be determined by up to two attributes. No other attributes (e.g., `member`, `first_order`, `courier`) explain their inclusion. This suggests a potential exception or alternative rule not captured by the given attributes.

## Evidence
- **R11**: Successful sealing with items `a`, `b`, `c`, `e` when `birthday` and `gift_wrap` are true. No evidence for `f`, `x`, or `y`.
- **Unresolved**: The inclusion of `a` and `b` lacks a clear attribute-based justification, leaving room for alternative explanations.
```
