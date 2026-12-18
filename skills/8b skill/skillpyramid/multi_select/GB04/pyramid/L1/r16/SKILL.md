---
name: multi-select-gb04-r16
description: |
  Gift Packing Skill (Provisional) with base gift wrap requirements
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required if `member` is true.  
- **b (Cookies)**: Required if `member` is true.  
- **d (Tasting sample)**: Required if `first_order` is true.  
- **c (Birthday card)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true.  
- **x (Brand sticker)**: Required if `member` or `first_order` is true.  
- **y (Coaster)**: Untested; no evidence confirms or rules out dependency on `courier` or other attributes.

## Packing & Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: core gift wrap items]
2. Pack `b` (Cookies) if `member` is true.  
3. Pack `a` (Tea) if `member` is true.  
4. Pack `d` (Tasting sample) if `first_order` is true.  
5. Pack `c`, `f` if `gift_wrap` is true.  
6. Seal the box only after including exactly the required items (no extras, no omissions).  

## Unresolved Uncertainty
- **y (Coaster)**: No trajectory confirms or denies its inclusion under `courier` = true.  
- **x (Brand sticker)**: Could depend on additional attributes (e.g., `courier` or `birthday`).  
- **c, f**: Dependency on `gift_wrap` is inferred from R16, but no other trajectories validate this.  

## Cited Evidence
- **R16**: `gift_wrap` = false → `c`, `f` excluded; `member` = true → `a`, `b` included; `first_order` = true → `d` included.  
- **Untested possibilities**: `y` might depend on `courier`, or `x` could require `birthday`.
