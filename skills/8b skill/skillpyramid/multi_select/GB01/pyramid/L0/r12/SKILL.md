---
name: multi-select-gb01-r12
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes  

#### Applicability Rules  
- **Item c (Birthday card):** Required **if birthday** is true.  
  - *Evidence:* In trajectory R12, birthday is true, and item c is included in the sealed box.  
  - *Unresolved:* No conflicting evidence; this rule is consistent with the observed case.  

- **Item d (Tasting sample):** Required **if gift_wrap** is true.  
  - *Evidence:* In trajectory R12, gift_wrap is true, and item d is included.  
  - *Unresolved:* Could depend on other attributes (e.g., first_order or member), but no evidence contradicts this.  

- **Item e (Decorative ribbon):** Required **if gift_wrap** is true.  
  - *Evidence:* In trajectory R12, gift_wrap is true, and item e is included.  
  - *Unresolved:* Could also depend on other attributes, but no evidence contradicts this.  

- **Item a (Tea) and b (Cookies):** Required **if first_order** is true.  
  - *Evidence:* In trajectory R12, first_order is true, and both items are included.  
  - *Unresolved:* Could also depend on member status (which is true here), but this is not confirmed by other examples.  

#### Packing and Sealing Procedure  
1. **Pack items** based on the following conditions:  
   - Always include **c** if birthday is true.  
   - Always include **d** and **e** if gift_wrap is true.  
   - Include **a** and **b** if first_order is true (or possibly member, but this is unconfirmed).  
2. **Seal** the box only after confirming all required items are packed and no unneeded items are present.  

#### Unresolved Uncertainty  
- **Items f (Extra cushioning pad), x (Brand sticker), y (Coaster):** No evidence from R12 indicates their inclusion or exclusion rules. Their conditions may depend on other attributes (e.g., courier, member, or first_order), but this cannot be determined from the single trajectory.  
- **Alternative for a and b:** Could depend on member status instead of first_order, but this is not ruled out.  

#### Cited Evidence  
- Trajectory R12: birthday=true, gift_wrap=true, first_order=true, member=true, courier=false. The sealed box includes c, d, e, a, b.  
- No failed attempts are provided to test alternative rules.  

This skill applies to the observed conditions in R12 but may require refinement with additional data.
