---
name: multi-select-gb05-r01
description: |
  Gift Packing Skill for Profile-14 with conditional item packing
---

# Gift Packing Skill for Profile-14

## Applicability Rules
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Never required (not included in any successful box for `birthday=false`).  
- **d (Tasting sample):** Required if `first_order` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** No evidence of inclusion; may be optional or context-dependent.  
- **x (Brand sticker):** No evidence of inclusion; may be optional or context-dependent.  
- **y (Coaster):** Not required (included in R01 but led to task failure due to excess items).

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: first_order=true | provides: item selection based on attributes]
2. Pack **a**, **b**, and **d** if `first_order` is true.  
3. Pack **e** if `gift_wrap` is true.  
4. Avoid packing **y** unless explicitly required by an untested rule (e.g., `courier=true`).  
5. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- **f (Extra cushioning pad):** No historical data to determine inclusion conditions.  
- **x (Brand sticker):** No historical data to determine inclusion conditions.  
- **y (Coaster):** Possible inclusion under untested scenarios (e.g., `courier=true` or `member=true`), but evidence from R01 suggests it is not required.  

## Cited Evidence
- **R01:** Task failure occurred due to inclusion of **y** (coaster) when `gift_wrap=true` and `first_order=true`, indicating **y** is not required.  
- **R01:** Rewards for **a**, **b**, **d**, and **e** confirm their inclusion under `first_order=true` and `gift_wrap=true`.
