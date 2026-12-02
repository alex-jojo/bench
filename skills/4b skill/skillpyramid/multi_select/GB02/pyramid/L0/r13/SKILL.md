---
name: multi-select-gb02-r13
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Never required.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack items** based on the order attributes:
   - If `first_order` is true, include **a** and **b**.
   - If `birthday` is true, include **c**.
   - If `courier` is true, include **d** and **f**.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **c (Birthday card)**: The recorded attempt (R13) includes **c** despite `birthday` being false, suggesting a possible exception or error in the policy. However, the sealed box in R13 is invalid, so **c** is explicitly excluded when `birthday` is false.
- **x (Brand sticker)**: No evidence links `member` or `first_order` to **x**. Its absence in R13 (where `member` is true) supports the rule that it is never required.

## Evidence Cited
- **R13**: The sealed box contains **b, c, a, d, f** but fails due to **c** being included when `birthday` is false. This confirms **c** is required only if `birthday` is true. The inclusion of **a** and **d** aligns with `first_order` and `courier` conditions, respectively.
```
