---
name: multi-select-gb12-r05
description: |
  Skill: Gift Box Packing Rules for Profile-06 with conditional item inclusion
---

### Skill: Gift Box Packing Rules for Profile-06 with Conditional Item Inclusion

**Applicability Rules:**
- **a (Tea):** Required if `first_order` is true.  
  *Evidence: R05 (step 1) packs 'a' for a first_order, member, non-gift_wrap order. The successful box includes 'a' as a required item.*  
- **b (Cookies):** Required if `first_order` is true.  
  *Evidence: R05 (step 3) packs 'b' for the same profile. The successful box includes 'b' as a required item.*  
- **d (Tasting sample):** Required if `first_order` is true.  
  *Evidence: R05 (step 2) packs 'd' for the same profile. The successful box includes 'd' as a required item.*  
- **c (Birthday card):** Not required when `gift_wrap` is false.  
  *Evidence: R05’s successful box excludes 'c' despite `birthday` being false. The absence aligns with `gift_wrap` being false.*  
- **e (Decorative ribbon):** Not required when `gift_wrap` is false.  
  *Evidence: R05’s successful box excludes 'e' despite `gift_wrap` being false. The absence aligns with `gift_wrap` being false.*  
- **f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not required for this profile.  
  *Evidence: R05’s successful box excludes these items. No evidence in this record supports their inclusion.*  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: first_order or gift_wrap | provides: required items]  
2. Seal the box after confirming exactly one unit of each required item.  

**Unresolved Uncertainty:**  
- **Alternative for `c` and `e`:** Could they be required under other conditions (e.g., `birthday` true or `member` false)? This record does not test such scenarios.  
- **Generalization of `first_order`:** The rule for `a`, `b`, and `d` applies to this profile but may vary for others not observed here.  

**Citations:**  
- R05: Successful box includes `a`, `b`, `d` for `first_order` = true, `gift_wrap` = false. Excludes `c`, `e`, and other items.
