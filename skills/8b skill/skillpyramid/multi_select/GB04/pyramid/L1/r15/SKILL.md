---
name: multi-select-gb04-r15
description: |
  Gift Packing Skill (Profile-06) with base gift wrap item reuse
---

# Gift Packing Skill (Profile-06)

## Applicability Rules
- **a (Tea):** Required when `first_order` is true and `gift_wrap` is false.  
  *Evidence: R15 (step 3, reward 1)*  
- **b (Cookies):** Required when `first_order` is true and `gift_wrap` is false.  
  *Evidence: R15 (step 2, reward 1)*  
- **d (Tasting sample):** Required when `first_order` is true and `gift_wrap` is false.  
  *Evidence: R15 (step 1, reward 1)*  
- **c (Birthday card):** Never required when `birthday` is false.  
  *Evidence: R15 (absent in final box)*  
- **e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster):** No tested conditions.  
  *Unresolved: Could depend on unobserved attributes or policies.*

## Packing & Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]  
2. If `gift_wrap` is false:  
   a. Pack `d` (Tasting sample) first.  
   b. Pack `b` (Cookies).  
   c. Pack `a` (Tea).  
3. Seal the box.  

## Unresolved Uncertainty
- **Tasting sample (d):** May be conditionally required for `first_order` or `member` status, but no other trajectories confirm this.  
- **Cookies (b) and Tea (a):** Could be standard items for new members, but this is not universally validated.  
- **Birthday card (c):** Absent in this case, but absence does not confirm a universal rule.  
``` 

**Note:** This skill is provisional and applies only to the observed profile (`birthday: false`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: false`). Alternative explanations remain possible for untested items.
