---
name: multi-select-gb10-r06
description: |
  Skill: Gift Wrapping Inclusion Rules with Reuse
---

### Skill: Gift Wrapping Inclusion Rules  
**Applicability:**  
- **a (Tea):** Required when `gift_wrap` is true.  
- **b (Cookies):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.  
- **e (Decorative ribbon):** Unresolved; no evidence in this trajectory.  
- **c (Birthday card):** Unresolved; no evidence in this trajectory.  
- **x (Brand sticker):** Unresolved; no evidence in this trajectory.  
- **y (Coaster):** Unresolved; no evidence in this trajectory.  

**Procedure:**  
1. If `gift_wrap` is true, [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: packing a, b, f].  
2. Seal the box only after confirming exactly these items (no extras, no omissions).  

**Unresolved Uncertainty:**  
- The role of `birthday`, `member`, `first_order`, or `courier` in inclusion remains untested in this trajectory.  
- Items **e**, **c**, **x**, and **y** may depend on other attributes not observed here.  

**Evidence:**  
- Trajectory **R06** (step 3): `gift_wrap` = true, and the successful box contains **a**, **b**, **f**.  
- No conflicting evidence in this single example.  

**Note:** This rule applies only to the observed conditions. Other scenarios may require additional items.
