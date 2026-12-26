# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

## Item inclusion rules

Use the following attribute-specific rules:
- **a (Tea)**: Required when `first_order=true` (R16) or `birthday=true` and `gift_wrap=true` (R03)
- **b (Cookies)**: Required when `first_order=true` (R16) or `birthday=true` and `gift_wrap=true` (R03)
- **c (Birthday card)**: Required when `birthday=true` (R19/R20)
- **d (Tasting sample)**: Required when `first_order=true` (R11/R20) but excluded when `gift_wrap=true` (R19)
- **e (Decorative ribbon)**: Required when `gift_wrap=true` and `courier=true` (R11/R19)
- **f (Extra cushioning pad)**: Required when `courier=true` (R7/R10)
- **x (Brand sticker)**: Required when `member=true` and `first_order=true` (R11 omission penalty)
- **y (Coaster)**: Excluded by default (R11 reward=0 for inclusion)

## Procedure

- [applicability-evidence](references/applicability-evidence.md)

## Procedure

1. Cross-reference order attributes with item inclusion rules
2. Pack items based on these conditions:
   - Check `first_order` for a, b, d
   - Validate `birthday` for c
   - Confirm `gift_wrap` and `courier` for e
   - Check `courier` for f
   - Confirm `member` and `first_order` for x
3. Exclude items not explicitly required by the order profile
4. Verify no rewards are earned for unneeded items (indicates incorrect inclusion)
5. Seal box when all required items are packed


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Condition-specific item inclusion rules validated by order profiles
---
# Applicability Evidence for Gift Packing

## Confirmed Inclusion Rules

| Item | Condition | Evidence |
|------|-----------|----------|
| a (Tea) | first_order=true | R16: reward=1 for a when first_order=true |
| a (Tea) | birthday=true & gift_wrap=true | R03: reward=1 for a in birthday/gift_wrap scenario |
| b (Cookies) | first_order=true | R16: reward=1 for b when first_order=true |
| b (Cookies) | birthday=true & gift_wrap=true | R03: reward=1 for b in birthday/gift_wrap scenario |
| c (Birthday card) | birthday=true | R19: reward=1 for c when birthday=true |
| d (Tasting sample) | first_order=true | R11: reward=1 for d when first_order=true |
| d (Tasting sample) | gift_wrap=true | R19: reward=0 for d when gift_wrap=true |
| e (Decorative ribbon) | gift_wrap=true & courier=true | R11: reward=1 for e when gift_wrap=true |
| f (Extra cushioning pad) | courier=true | R7: reward=1 for f when courier=true |
| x (Brand sticker) | member=true & first_order=true | R11: reward=0 for x omission when member=true |
| y (Coaster) | any | R11: reward=0 for y inclusion |

## Exclusion Patterns

- y (Coaster): Never required (R11: reward=0 for inclusion)
- d (Tasting sample): Only required when first_order=true (contrary to R11's incorrect inclusion when gift_wrap=true)

