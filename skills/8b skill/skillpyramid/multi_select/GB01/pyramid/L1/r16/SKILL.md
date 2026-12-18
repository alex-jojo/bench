---
name: multi-select-gb01-r16
description: |
  Gift-Packing Skill for Profile-14 with conditional item reuse
---

## Gift-Packing Skill for Profile-14

### Applicability Rules
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **a (Tea)**: Required when `first_order` is true.  

### Packing & Sealing Procedure
1. **Pack** `d` (Tasting sample) if `gift_wrap` is true.  
2. **Pack** `b` (Cookies) if `first_order` is true.  
3. **Pack** `a` (Tea) if `first_order` is true.  
4. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: c]  
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: e]  
6. [reuse skill: conditional-item-inclusion | when: courier is true | provides: f]  
7. **Seal** the box only after all required items are packed.  

### Unresolved Uncertainty
- **x (Brand sticker)**: Not included in R16; no evidence for or against its inclusion.  
- **y (Coaster)**: Not included in R16; no evidence for or against its inclusion.  

### Evidence Cited
- **R16**: `gift_wrap` = true, `first_order` = true. Final box contains `d`, `b`, `a`, `e`.  
- **Constraints**: No conflicting examples in this trajectory.
