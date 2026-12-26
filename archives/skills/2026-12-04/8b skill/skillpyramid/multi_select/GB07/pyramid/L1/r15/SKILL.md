---
name: multi-select-gb07-r15
description: |
  Gift Box Inclusion Rules (Profile-15) with conditional item inclusion reuse
---

### Skill: Gift Box Inclusion Rules (Profile-15)

#### Applicability Rules
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **a (Tea)**: Required when `first_order` is true.  

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]
2. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]
4. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]
5. Avoid packing **x** (Brand sticker) or **y** (Coaster) unless explicitly required by other attributes.  
6. Seal the box only after confirming all required items are included and no unneeded items are present.  

#### Unresolved Uncertainty
- **x (Brand sticker)**: Not included in any successful box.  
- **a (Tea)**: Inclusion depends on `first_order`, not `member` or `courier`.  

#### Evidence Cited
- **R15**: Successful boxes contain **b, c, e, a** with no unneeded items.
