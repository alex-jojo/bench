---
name: multi-select-gb06-r06
description: |
  Gift-Packing Skill for Profile-29
---

```markdown
# Gift-Packing Skill for Profile-29

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true and `first_order` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Not included in this case; evidence rules out its requirement when `birthday` is true and `gift_wrap` is true (untested possibility remains).
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true and `birthday` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Not included; no evidence for inclusion under any attributes.
- **y (Coaster)**: Not included; no evidence for inclusion under any attributes.

## Packing and Sealing Procedure
1. **Pack** items based on the following conditions:
   - If `gift_wrap` is true, include **b**, **e**, **f**.
   - If `first_order` is true, include **a**.
   - If `courier` is true, include **d**.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **c (Birthday card)**: Not included in this case, but its inclusion may depend on unobserved attributes (e.g., `member` status or `first_order`).
- **x (Brand sticker)** and **y (Coaster)**: No evidence supports their inclusion under any attributes; alternative explanations (e.g., store policy variations) remain untested.

## Cited Evidence
- **R06**: Successful packing of **a**, **b**, **d**, **e**, **f** when `gift_wrap` and `birthday` are true, `first_order` is true, and `courier` is true. **c**, **x**, and **y** are excluded.
```
