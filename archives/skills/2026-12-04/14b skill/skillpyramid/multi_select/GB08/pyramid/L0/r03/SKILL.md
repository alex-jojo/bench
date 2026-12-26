---
name: multi-select-gb08-r03
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Item Inclusion Rules (Based on R03, profile-06)
- **a (Tea)**: Required when `first_order` is true.  
  - Observed in R03 (first_order: true) with reward=1 for first pack.  
- **b (Cookies)**: Required when `first_order` is true.  
  - Observed in R03 (first_order: true) with reward=1 for first pack.  
- **c (Birthday card)**: Not required when `birthday` is false.  
  - Not packed in R03 (birthday: false).  
- **d (Tasting sample)**: Not required in this profile.  
  - Not packed in R03.  
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false.  
  - Packed in R03 (gift_wrap: false) but no reward, suggesting it is unneeded.  
- **f (Extra cushioning pad)**: Not required when `courier` is false.  
  - Packed in R03 (courier: false) but no reward, suggesting it is unneeded.  
- **x (Brand sticker)**: Not required for `member` status.  
  - Packed in R03 (member: true) but no reward, suggesting it is unneeded.  
- **y (Coaster)**: Not required for `first_order` or `member`.  
  - Packed in R03 (first_order: true, member: true) but no reward, suggesting it is unneeded.  

#### Packing Procedure
1. **Check order attributes**: Confirm `first_order`, `birthday`, `gift_wrap`, `courier`, and `member`.  
2. **Pack required items**:  
   - If `first_order` is true, pack **a (Tea)** and **b (Cookies)**.  
   - Exclude all other items unless further evidence links them to other attributes.  
3. **Seal the box**: Ensure only required items are present (no duplicates or extraneous items).  

#### Unresolved Uncertainty
- **R03's failure** may stem from including unneeded items (`x`, `f`, `y`, `e`) or omitting a required item (e.g., `d` if it were required).  
- **No evidence** for conditions involving `member` (true in R03) or `courier` (false in R03).  
- **Single trajectory** limits ability to distinguish between attributes (e.g., `first_order` vs. `member`).  

#### Example Constraints
- **R03** shows that packing `a` and `b` earns rewards, but adding other items does not.  
- **No other trajectories** are available to confirm rules for `member`, `courier`, or `birthday` (false in R03).  

> **Note**: This skill is provisional. Further data is needed to confirm rules for attributes other than `first_order`.
