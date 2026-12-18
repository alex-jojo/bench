---
name: multi-select-gb01-r13
description: |
  Gift Packing Skill (Provisional) with delegated conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- [reuse skill: conditional-item-inclusion | when: birthday is true | provides: item c]
- [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: item e]
- [reuse skill: conditional-item-inclusion | when: courier is true | provides: item f]
- **a (Tea):** Required when `gift_wrap` is true and `first_order` is true. (Observed in R13)
- **b (Cookies):** Required when `gift_wrap` is true and `first_order` is true. (Observed in R13)
- **d (Tasting sample):** Required when `gift_wrap` is true. (Observed in R13)
- **x (Brand sticker):** Required when `gift_wrap` is true. (Observed in R13)
- **y (Coaster):** Untested; no evidence confirms or denies its inclusion. (Not used in R13)

## Packing & Sealing Procedure
1. Pack items managed by `conditional-item-inclusion` first to ensure attribute-based compliance.
2. Add `d` (Tasting sample), `x` (Brand sticker) for structural and branding needs.
3. Include `a` (Tea) and `b` (Cookies) if `first_order` is true and `gift_wrap` is active.
4. Seal only after confirming all required items are included and no extras are present.

## Unresolved Uncertainty
- **Coaster (y):** No trajectory confirms its inclusion or exclusion. May depend on unobserved attributes like `courier` or `member` status.
- **Birthday card (c):** Excluded in R13 despite `gift_wrap` being true, but `birthday` was false. Could be conditionally required when `birthday` is true and `gift_wrap` is active.
- **Tasting sample (d):** Observed in R13 but not in other trajectories. May be optional or context-dependent.
