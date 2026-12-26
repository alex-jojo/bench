---
name: multi-select-gb11-r16
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules
- **Item `a` (Tea)**: Required when `gift_wrap` is true.  
- **Item `b` (Cookies)**: Required when `gift_wrap` is true.  
- **Item `d` (Tasting sample)**: Required when `gift_wrap` is true.  
- **Item `e` (Decorative ribbon)**: Required when `gift_wrap` is true.  

#### Packing and Sealing Procedure
1. Pack items `a`, `b`, `d`, and `e` in any order.  
2. Seal the box when all four items are included and no others.  

#### Observations from Trajectory R16
- **Order attributes**: `birthday` = true, `member` = true, `first_order` = true, `gift_wrap` = true, `courier` = false.  
- **Box contents**: `["a", "b", "d", "e"]` (Tea, Cookies, Tasting sample, Decorative ribbon).  
- **Task success**: true.  

#### Unresolved Uncertainties
- **Item `c` (Birthday card)**: Not included despite `birthday` = true. Could be conditionally required (e.g., if `first_order` = true and `member` = true) or unrelated to this profile.  
- **Items `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)**: No evidence of inclusion in this or other trajectories. Their conditions are untested.  

#### Constraints
- The evidence rules out `c`, `f`, `x`, and `y` as required in this profile.  
- Untested possibilities include conditional requirements for `c` or other items under different attribute combinations.  

> **Note**: This skill is provisional. Additional trajectories are needed to confirm or refine the inclusion conditions for all items.
