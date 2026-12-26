---
name: multi-select-gb08-r13
description: |
  Skill: Gift Box Packing Policy (Based on R13)
---

### Skill: Gift Box Packing Policy (Based on R13)

#### Applicability Rules
- **Item `a` (Tea)**: Required when `birthday` is **true**.  
  *Evidence*: Packed in R13 (reward=1), and task success failed due to incorrect items.  
- **Item `b` (Cookies)**: Required when `gift_wrap` is **true**.  
  *Evidence*: Packed in R13 (reward=1), and task success failed due to incorrect items.  
- **Item `c` (Birthday card)**: Required when `birthday` is **true**.  
  *Evidence*: Not packed in R13 (task failed), but logically implied for birthday occasions.  
- **Item `e` (Decorative ribbon)**: Required when `gift_wrap` is **true**.  
  *Evidence*: Not packed in R13 (task failed), but logically implied for gift wrapping.  
- **Item `f` (Extra cushioning pad)**: Required when `courier` is **true**.  
  *Evidence*: Packed in R13 (reward=1), and task success failed due to incorrect items.  
- **Item `x` (Brand sticker)**: **Never required**.  
  *Evidence*: Packed in R13 (reward=0), and task success failed due to incorrect items.  
- **Items `d`, `y`**: No observed requirement in R13.  
  *Unresolved*: No evidence for inclusion or exclusion.  

#### Packing and Sealing Procedure
1. **Pack required items** based on the order attributes:  
   - If `birthday` is true: Include `a` (Tea) and `c` (Birthday card).  
   - If `gift_wrap` is true: Include `b` (Cookies) and `e` (Decorative ribbon).  
   - If `courier` is true: Include `f` (Extra cushioning pad).  
2. **Avoid unneeded items**: Exclude `x` (Brand sticker) and any items not explicitly required.  
3. **Seal the box** only when all required items are included and no extras are present.  

#### Unresolved Uncertainty
- **Items `d` (Tasting sample)** and **`y` (Coaster)**: No evidence in R13 for their inclusion or exclusion.  
- **Item `c` (Birthday card)**: Not packed in R13, but logically required for `birthday=true`. This discrepancy may indicate a missing rule or an error in the example.  

#### Cited Trajectory
- **R13**: Task failed due to missing `c` and `e`, and inclusion of `x`. Reward data confirms `a`, `b`, and `f` were required, while `x` was unneeded.
