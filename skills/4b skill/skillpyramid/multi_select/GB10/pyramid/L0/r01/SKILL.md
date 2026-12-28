---
name: multi-select-gb10-r01
description: |
  Gift Packing Skill for Profile-25
---

```markdown
# Gift Packing Skill for Profile-25

## Applicability
- **a (Tea):** Required when `gift_wrap` is true.
- **b (Cookies):** Required when `gift_wrap` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **y (Coaster):** Never required.

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `c`, `e`, and `f` based on the order attributes.
2. **Seal** the box only when it contains exactly one unit of each required item (a, b, c, e, f) and no other items.

## Unresolved Uncertainty
- **d (Tasting sample)** and **x (Brand sticker)**: No evidence from this trajectory determines their inclusion. They may be required under other conditions not specified here.
- **y (Coaster)**: The example included it but it was unneeded, suggesting it is not required. However, this is an untested possibility and not definitively ruled out by the evidence.

## Evidence Constraints
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by the need to include it for a correct seal).
- **y (Coaster)**: Unneeded in this case, but not ruled out by the evidence. Alternative explanations exist for its inclusion.
```
