---
name: multi-select-gb08-r19
description: |
  Gift-Packing Skill for Profile-02 with reusable cushioning logic
---

# Gift-Packing Skill for Profile-02

## Applicability Rules (Provisional)
- **a (Tea)**: Included when `member` is true. (Observed in R19)
- **b (Cookies)**: Included when `member` is true. (Observed in R19)
- **c (Birthday card)**: Excluded when `birthday` is false. (Not packed in R19 where `birthday` was false)
- **d (Tasting sample)**: Included when `member` is true. (Observed in R19)
- **e (Decorative ribbon)**: No evidence for inclusion or exclusion. (Not present in R19)
- **x (Brand sticker)**: No evidence for inclusion or exclusion. (Not present in R19)
- **y (Coaster)**: No evidence for inclusion or exclusion. (Not present in R19)

## Packing and Sealing Procedure
1. Pack `d` (Tasting sample), `b` (Cookies), and `a` (Tea) if `member` is true.
2. Exclude `c` (Birthday card) if `birthday` is false.
3. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f for courier delivery]
4. Do not assume inclusion of items e, x, or y based on this trajectory alone.
5. Seal the box after packing exactly one unit of each required item.

## Uncertainty and Alternatives
- **Unresolved cases**: The inclusion conditions for items `e`, `x`, and `y` remain untested in this trajectory. Other attributes (e.g., `first_order`, `gift_wrap`) may influence these items in unseen scenarios.
- **Constraints**: The current evidence rules out `c` when `birthday` is false, and item f is now determined by the courier condition via reuse. Other dependencies remain unconfirmed.
