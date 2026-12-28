---
name: multi-select-gb09-r15
description: |
  Skill: Gift Box Packing for Profile-22
---

```markdown
# Skill: Gift Box Packing for Profile-22

## Applicability
- **a (Tea)**: Required if `first_order` is true and `courier` is true.
- **b (Cookies)**: Required if `first_order` is true and `courier` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **c (Birthday card)**: Never required when `birthday` is false.
- **e (Decorative ribbon)**: Unresolved; no clear attribute links in this case.
- **x (Brand sticker)**: Unresolved; no clear attribute links in this case.
- **y (Coaster)**: Unresolved; no clear attribute links in this case.

## Packing and Sealing Procedure
1. **Pack** items **a**, **b**, **d**, and **f** if `first_order` and `courier` are true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **e**, **x**, and **y** are not included in the observed successful box (R15) but may depend on untested attributes like `member` or `gift_wrap`, which are not explicitly linked in this case.
- The inclusion of **a** and **b** could also be influenced by `member` being true, but this is not confirmed by the single example.

## Evidence
- **R15** (successful): Items **a**, **b**, **d**, **f** are packed when `first_order` and `courier` are true. **c** is excluded due to `birthday` being false.
- **R15** (failed): No evidence for **e**, **x**, or **y** in this profile.
```
