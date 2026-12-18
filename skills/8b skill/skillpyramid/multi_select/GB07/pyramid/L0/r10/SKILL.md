---
name: multi-select-gb07-r10
description: |
  Skill: Gift Box Packing Policy for Gift Wrap Orders
---

### Skill: Gift Box Packing Policy for Gift Wrap Orders

#### Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true and `first_order` is true.  
  *Evidence*: In R10 (`gift_wrap: true`, `first_order: true`), `a` was packed (rewarded 1), and its inclusion aligns with the profile.  
- **b (Cookies)**: Required when `gift_wrap` is true and `first_order` is true.  
  *Evidence*: In R10, `b` was packed (rewarded 1), matching the profile.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  *Evidence*: In R10, `e` was packed (rewarded 1), and its inclusion aligns with the `gift_wrap` attribute.  
- **d (Tasting sample)**: **Untested possibility** (not required in this profile).  
  *Evidence*: In R10, `d` was packed but received 0 reward, indicating it was unneeded. This rules out its necessity for the current profile.  
- **c (Birthday card)**: **Not required** when `birthday` is false.  
  *Evidence*: In R10 (`birthday: false`), `c` was not packed, and the task failed, suggesting it is not included in this profile.  
- **f (Extra cushioning pad)**, **x (Brand sticker)**, **y (Coaster)**: **Unresolved**.  
  *Evidence*: No historical data for these items in this trajectory. Their inclusion conditions remain undetermined.  

#### Packing & Sealing Procedure
1. Pack `a`, `b`, and `e` if `gift_wrap` is true and `first_order` is true.  
2. Avoid packing `d` in this profile (untested).  
3. Seal only when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **d (Tasting sample)**: Could be required under other conditions (e.g., `member` or `courier` attributes), but evidence from R10 rules it out for `gift_wrap` + `first_order`.  
- **f, x, y**: No data to determine their inclusion rules. Further trajectories are needed to resolve.  

#### Cited Observations
- **R10**: `d` was packed but unrewarded, confirming it is unneeded for this profile.  
- **R10**: Task failure indicates the final box contained incorrect items (e.g., `d` instead of required items).
