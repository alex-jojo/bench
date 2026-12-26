---
name: multi-select-gb05-r17
description: |
  Provisional Skill for Gift Box Packing (Instance: R17)
---

### Provisional Skill for Gift Box Packing (Instance: R17)

#### **Item Inclusion Conditions**
- **a (Tea)**: Required when `member` is true.  
  - Observed in this episode (member: true) with reward=1 for first successful pack.  
- **b (Cookies)**: Required when `member` is true.  
  - Observed in this episode (member: true) with reward=1 for first successful pack.  
- **c (Birthday card)**: Not required when `birthday` is false.  
  - Packed in this episode (birthday: false), but reward=0 indicates it was unneeded.  
- **d (Tasting sample)**: Not required in this profile.  
  - Packed but reward=0; no evidence of requirement under current attributes.  
- **e (Decorative ribbon)**: Not required in this profile.  
  - Packed but reward=0; no evidence of requirement under current attributes.  
- **x (Brand sticker)**: Not required when `member` is true.  
  - Packed but reward=0; no evidence of requirement under current attributes.  
- **f (Extra cushioning pad)**: Not observed in this episode.  
- **y (Coaster)**: Not observed in this episode.  

#### **Packing and Sealing Procedure**
1. Pack **a (Tea)** and **b (Cookies)** first, as they are required when `member` is true.  
2. Avoid packing **c (Birthday card)** unless `birthday` is true.  
3. Do not pack **d, e, x** under the current profile attributes (`member`: true, `birthday`: false, `first_order`: false, `gift_wrap`: false, `courier`: false).  
4. Seal the box only when it contains exactly one unit of **a** and **b** and no other items.  

#### **Unresolved Uncertainty**
- **Alternative explanations**: The policy may require additional items (e.g., `x` or `d`) under untested conditions (e.g., `gift_wrap`: true or `courier`: true).  
- **Single example constraints**: This profile cannot establish universal rules (e.g., "always required" or "never required").  
- **No evidence**: Items **f** and **y** are not referenced in this episode, so their inclusion conditions remain unknown.  

#### **Observation Constraints**
- **Failed task (R17)**: The sealed box included unneeded items (**c, d, e, x**), violating the requirement for exact item counts.  
- **Reward data**: Confirms **a** and **b** were required, while others were unneeded in this profile.  

This skill is provisional and must be validated against additional episodes with varying order attributes.
