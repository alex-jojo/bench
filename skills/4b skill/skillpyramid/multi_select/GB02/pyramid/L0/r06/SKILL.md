---
name: multi-select-gb02-r06
description: |
  Gift Packing Skill for Profile-18
---

```markdown
# Gift Packing Skill for Profile-18

## Applicability
- **a (Tea)**: Required if `member` is true (supported by R06, where `member` is true and `a` is packed)
- **b (Cookies)**: Required if `member` is true (supported by R06, where `member` is true and `b` is packed)
- **c (Birthday card)**: Never required (birthday is false in R06, and not packed)
- **d (Tasting sample)**: Never required (no attribute links in R06)
- **e (Decorative ribbon)**: Never required (gift_wrap is false in R06, and not packed)
- **f (Extra cushioning pad)**: Required if `courier` is true (supported by R06, where `courier` is true and `f` is packed)
- **x (Brand sticker)**: Required if `member` is true (supported by R06, where `member` is true and `x` is packed)
- **y (Coaster)**: Unresolved (no attribute links in R06)

## Packing and Sealing Procedure
1. **Pack** `x` (Brand sticker) if `member` is true.
2. **Pack** `f` (Extra cushioning pad) if `courier` is true.
3. **Pack** `a` (Tea) and `b` (Cookies) if `member` is true (unconfirmed necessity, as R06's sealed box failed to meet criteria).
4. **Seal** when box contains exactly one unit of all required items.

## Unresolved Uncertainty
- **y (Coaster)**: No evidence links it to any order attribute. May be required in other profiles but untested here.
- **a (Tea)** and **b (Cookies)**: Pack in R06 but task_success was false, suggesting they may not be required in all cases. Further evidence needed to confirm.

## Cited Evidence
- **R06**: `member` true, `courier` true → packed `x`, `b`, `f`, `a`. Sealed box missing required items (task_success false).
```
