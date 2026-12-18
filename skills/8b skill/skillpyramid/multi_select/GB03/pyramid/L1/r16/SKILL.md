---
name: multi-select-gb03-r16
description: |
  Gift Box Packing Skill (Provisional) with Conditional Item Inclusion
---

## Gift Box Packing Skill (Provisional) with Conditional Item Inclusion

### Applicability Rules
- **a (Tea)**: Required if `member` is true **and** `first_order` is true.  
- **b (Cookies)**: Required if `member` is true **and** `first_order` is true.  
- **d (Tasting sample)**: Required if `first_order` is true.  
- **c (Birthday card)**: Untested; may depend on `birthday` or `gift_wrap` (e.g., excluded here due to `gift_wrap` being false).  
- **e (Decorative ribbon)**: [reuse skill: conditional-include-e-f | when: gift_wrap is true | provides: e inclusion]  
- **f (Extra cushioning pad)**: [reuse skill: conditional-include-e-f | when: courier is true | provides: f inclusion]  
- **x (Brand sticker)**: Untested; not included in this case.  
- **y (Coaster)**: Untested; not included in this case.  

### Packing Procedure
1. Pack **a**, **b**, and **d** if `first_order` is true and `member` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap is true | provides: e inclusion]  
3. [reuse skill: conditional-include-e-f | when: courier is true | provides: f inclusion]  
4. Seal the box after adding exactly these items (no extras).  

### Unresolved Uncertainty
- **c (Birthday card)**: Could be required for `birthday` = true, but excluded here due to `gift_wrap` = false. Requires testing with `gift_wrap` = true.  
- **x (Brand sticker)**: No evidence in this profile; may depend on other attributes not present here (e.g., `member` status).  
- **y (Coaster)**: No evidence in this profile; may depend on other attributes not present here.  

### Cited Evidence
- **R16**: Successful box contains **a**, **b**, **d** for `birthday` = true, `member` = true, `first_order` = true, `gift_wrap` = false.  
- **Excluded items**: **c**, **x**, **y** not included, but no explicit rules rule them out.
