---
name: multi-select-gb09-r12
description: |
  Skill: Gift Box Packing Rules for Profile-02 with Courier Cushioning
---

### Skill: Gift Box Packing Rules for Profile-02 with Courier Cushioning

#### Applicability Rules
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **d (Tasting sample)**: Required when `member` is true.  
- **x (Brand sticker)**: Required always.  
- **c (Birthday card)**: Not required when `gift_wrap` is false.  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **y (Coaster)**: Not required for this profile.  

#### Packing and Sealing Procedure
1. **Pack** `x` (Brand sticker) first.  
2. [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
3. **Pack** `d` (Tasting sample) if `member` is true.  
4. **Pack** `b` (Cookies) if `member` is true.  
5. **Pack** `a` (Tea) if `member` is true.  
6. **Seal** the box **only** after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- **Item `x` (Brand sticker)**: The inclusion in R12's final box (with `task_success`: false) suggests it may not be required for this profile, but its inclusion was not penalized in step rewards. This contradicts the assumption of always requiring `x`. Further evidence is needed to resolve this ambiguity.  
- **Items `c`, `e`, `y`**: The absence of these in the final box (despite `gift_wrap` being false) does not definitively rule out their necessity for other profiles.  

#### Cited Evidence
- **Trajectory R12**: The final box included `x`, `d`, `b`, `a` but failed `task_success`, indicating potential over-inclusion or missing items.  
- **Step Rewards**: Packing `x` in R12 earned 0 reward, suggesting it may not be required for this profile.
