---
name: multi-select-gb07-r17
description: |
  Gift Packing Skill for Profile-13 with Conditional Item Inclusion
---

## Gift Packing Skill for Profile-13

### Applicability Rules
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Established by R17: When `gift_wrap` was true, e was included in the sealed box.*  
- **a (Tea)**: Unresolved. Included in R17 but no attribute correlation identified.  
- **b (Cookies)**: Unresolved. Included in R17 but no attribute correlation identified.  
- **c (Birthday card)**: Unresolved. Not included in R17 despite `birthday` being true; could depend on other attributes.  
- **d (Tasting sample)**: Unresolved. Not included in R17; no evidence for inclusion rules.  
- **f (Extra cushioning pad)**: Unresolved. Not included in R17; no evidence for inclusion rules.  
- **x (Brand sticker)**: Unresolved. Not included in R17; no evidence for inclusion rules.  
- **y (Coaster)**: Unresolved. Not included in R17; no evidence for inclusion rules.  

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: conditional packing of e]
2. Pack `a` and `b` in R17, but their inclusion conditions remain untested.  
3. **Seal** only when the box contains exactly the required items (confirmed by `task_success`).  

### Unresolved Uncertainty
- **a** and **b** may depend on attributes not observed in R17 (e.g., `member`, `first_order`).  
- **c** could be required for `birthday`-marked orders, but R17’s exclusion does not rule this out.  
- No evidence confirms or denies requirements for **d**, **f**, **x**, or **y**.
