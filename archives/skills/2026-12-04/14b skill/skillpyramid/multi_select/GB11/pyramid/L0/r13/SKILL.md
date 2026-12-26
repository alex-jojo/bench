---
name: multi-select-gb11-r13
description: |
  Provisional Skill for Gift Box Packing (Based on R13)
---

### Provisional Skill for Gift Box Packing (Based on R13)

#### **Item Inclusion Rules**
- **Item `a` (Tea):** Required when `first_order` is true.  
  - *Evidence:* Packed in R13 (reward = 1), and task failed due to extraneous items, not missing `a`.  
- **Item `b` (Cookies):** Required when `first_order` is true.  
  - *Evidence:* Packed in R13 (reward = 1), and task failed due to extraneous items, not missing `b`.  
- **Item `d` (Tasting sample):** Required when `first_order` is true.  
  - *Evidence:* Packed in R13 (reward = 1), and task failed due to extraneous items, not missing `d`.  
- **Item `f` (Extra cushioning pad):** Required when `courier` is true.  
  - *Evidence:* Packed in R13 (reward = 1), and task failed due to extraneous items, not missing `f`.  
- **Item `e` (Decorative ribbon):** **Excluded** when `gift_wrap` is false.  
  - *Evidence:* Packed in R13 (reward = 0), indicating it was unneeded for `gift_wrap` = false.  

#### **Packing and Sealing Procedure**
1. Pack items `a`, `b`, `d`, and `f` if their respective conditions (`first_order`, `courier`) are met.  
2. **Do not** pack item `e` when `gift_wrap` is false.  
3. Seal the box **only** when it contains exactly the required items (no extras, no omissions).  

#### **Unresolved Uncertainties**
- **Item `x` (Brand sticker) and `y` (Coaster):** No evidence in R13 or other records to determine their inclusion rules.  
- **Item `c` (Birthday card):** Not tested in R13 (birthday = false), so its inclusion conditions remain unresolved.  
- **Item `e` (Decorative ribbon):** Could be required under other conditions (e.g., `gift_wrap` = true or `member` = true), but this case does not test those scenarios.  

#### **Cited Trajectory**
- **R13:** Task failed due to inclusion of unneeded item `e` (reward = 0) and possibly missing required items (though rewards for `a`, `b`, `d`, `f` suggest they were included).  

This skill is provisional and must be validated against additional trajectories with matching or conflicting order attributes.
