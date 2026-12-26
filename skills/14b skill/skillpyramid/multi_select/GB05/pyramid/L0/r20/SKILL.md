---
name: multi-select-gb05-r20
description: |
  Gift-Packing Skill for Store Instance
---

### Gift-Packing Skill for Store Instance

#### Item Inclusion Rules (Applicability)
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)**: No evidence of inclusion in this profile.  

#### Packing and Sealing Procedure
1. Pack one unit each of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.  
2. Seal the box using `seal()` after all required items are added.  

#### Unresolved Uncertainty
- This profile (`first_order=true`, `birthday=false`, `gift_wrap=false`, `courier=true`) shows only one successful example. No other trajectories are available to confirm whether `first_order` alone is sufficient or if other attributes (e.g., `courier`, `member`) interact with it.  
- **Untested possibility**: Could `courier=true` require additional items (e.g., `f`)? Not ruled out by this data.  
- **Evidence rules out**: `c`, `e`, `f`, `x`, `y` are not required in this profile, as their absence did not trigger a failure.  

#### Cited Trajectory
- **R20**: Confirmed inclusion of `a`, `b`, `d` when `first_order=true`. No reward penalties for omitting other items.
