---
name: multi-select-gb05-r15
description: |
  Provisional Skill: Gift Box Packing Policy (Profile-22)
---

### Provisional Skill: Gift Box Packing Policy (Profile-22)

#### **Item Inclusion Conditions**
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **x (Brand sticker)**: **Not required** when `gift_wrap` is false (as in this case).  

#### **Unresolved Cases**
- **c (Birthday card)**: Not observed in this episode (birthday = false). Could be required if `birthday` is true.  
- **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **y (Coaster)**: No evidence of inclusion or exclusion.  
- **Other conditions**: No data to confirm rules for `member` or `gift_wrap` beyond `x`'s exclusion here.  

#### **Packing Procedure**
1. Pack **a**, **b**, and **d** if `first_order` is true and `courier` is true.  
2. **Avoid** packing **x** unless `gift_wrap` is true.  
3. Seal the box only when it contains **exactly one unit of a, b, and d** (no extras, no omissions).  

#### **Observations from R15**
- The failed box included **x**, which earned **0 reward** (unneeded item).  
- Correct items **a, b, d** were packed (each earned **1 reward**).  
- **task_success = false** due to the presence of **x** (invalid extra item).  

#### **Uncertainty**
- This single example cannot confirm or rule out other conditions (e.g., `member` or `gift_wrap` effects).  
- Alternative explanations exist for **d** (e.g., required only when `courier` is true and `first_order` is false).  

> **Note**: This skill applies to **profile-22** based on R15. Further data is needed to generalize rules across all profiles.
