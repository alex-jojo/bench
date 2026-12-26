---
name: multi-select-gb11-r13
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules
- **a (Tea)**: Included in this case (first_order: true). May be required for first-time customers.  
- **b (Cookies)**: Included in this case (first_order: true). May be required for first-time customers.  
- **d (Tasting sample)**: Included in this case (courier: true). May be required for courier deliveries.  
- **f (Extra cushioning pad)**: Included in this case (courier: true). May be required for courier deliveries.  
- **e (Decorative ribbon)**: Incorrectly included in this case (reward: 0). Not required when first_order: true and gift_wrap: false.  
- **c (Birthday card)**: Not included (birthday: false). Not required when birthday: false.  
- **x (Brand sticker)**, **y (Coaster)**: Not included. No evidence of inclusion in this profile.

#### Packing Procedure
1. Pack **d (Tasting sample)** and **f (Extra cushioning pad)** if **courier: true**.  
2. Pack **a (Tea)** and **b (Cookies)** if **first_order: true**.  
3. Exclude **e (Decorative ribbon)** when **gift_wrap: false** and **birthday: false**.  
4. Seal the box only when all required items are present and no unneeded items are added.  

#### Unresolved Uncertainty
- **e (Decorative ribbon)**: This example rules out its inclusion in this specific profile (first_order: true, gift_wrap: false). However, it may be required under other conditions (e.g., gift_wrap: true or birthday: true).  
- **c (Birthday card)**: Not tested here (birthday: false). Could be required if **birthday: true**.  
- **x (Brand sticker)**, **y (Coaster)**: No evidence of inclusion or exclusion in this profile. May depend on other attributes not observed here.  

#### Cited Trajectory
- **R13**: Task failed due to inclusion of **e (Decorative ribbon)**, which earned 0 reward. Correct box likely omitted **e** and included **a, b, d, f**.  

This skill is provisional and must be validated against additional examples.
