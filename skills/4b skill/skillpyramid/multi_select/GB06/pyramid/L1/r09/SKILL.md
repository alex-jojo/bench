---
name: multi-select-gb06-r09
description: |
  When to use multi-select-gb06-r09.
---

### Skill: Gift Packing Policy for Profile-30

**Applicability:**
- **c** (Birthday card): Required only if `birthday` is true.  
- **d** (Tasting sample): Required if `gift_wrap` is true.  
- **e** (Decorative ribbon): Required if `gift_wrap` is true.  
- **f** (Extra cushioning pad): Required if `gift_wrap` is true.  
- **a** (Tea): Required if `gift_wrap` is true **and** `first_order` is true.  
- **b** (Cookies): Required if `gift_wrap` is true **and** `first_order` is true.  
- **x** (Brand sticker): Unresolved; not included in this profile.  
- **y** (Coaster): Unresolved; not included in this profile.  

**Packing and Sealing Procedure:**  
1. [reuse skill: attribute-driven-packing | when: first_order is true | provides: item packing based on order attributes]  
2. [reuse skill: attribute-driven-packing | when: courier is true | provides: item packing based on order attributes]  
3. [reuse skill: attribute-driven-packing | when: gift_wrap is true | provides: item packing based on order attributes]  
4. [reuse skill: attribute-driven-packing | when: birthday is true | provides: item packing based on order attributes]  
5. [reuse skill: attribute-driven-packing | when: member is true | provides: item packing based on order attributes]  
6. Ensure exactly one unit of each required item and no extras  

**Unresolved Uncertainties:**  
- **x** and **y** may be required under other conditions not tested in this profile.  
- The inclusion of **a** and **b** depends on both `gift_wrap` and `first_order`, but this rule is untested in other profiles.  
- **c** is excluded here due to `birthday` being false, but this does not rule out other scenarios where `birthday` is true.
