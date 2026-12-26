---
name: multi-select-gb04-r17
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules
- **Item `f` ("Extra cushioning pad")**: Required when `courier` is true. Observed in R17 (courier: true) and absent in failed attempts with courier: false (untested).  
- **Item `a` ("Tea")**: Always required. Packed in R17 (task_success: true) and no conflicting evidence.  
- **Item `b` ("Cookies")**: Always required. Packed in R17 (task_success: true) and no conflicting evidence.  
- **Item `d` ("Tasting sample")**: Required when `first_order` is true. Observed in R17 (first_order: true) and absent in failed attempts with first_order: false (untested).  
- **Items `c` ("Birthday card"), `e` ("Decorative ribbon"), `x` ("Brand sticker"), `y` ("Coaster")**: No evidence of inclusion. Not present in R17 (birthday: false, gift_wrap: true) or other tested cases.  
- **Item `f` ("Extra cushioning pad")**: No evidence of exclusion when courier: false (untested).  

#### Packing and Sealing Procedure
1. Pack `a` ("Tea") and `b` ("Cookies") unconditionally.  
2. Add `f` ("Extra cushioning pad") if `courier` is true.  
3. Add `d` ("Tasting sample") if `first_order` is true.  
4. Seal the box only when exactly these items are present (no extras, no omissions).  

#### Unresolved Uncertainty
- **Gift wrap (`gift_wrap`)**: No direct link to items in R17 (gift_wrap: true, but no ribbon or card added). Could be irrelevant or require untested conditions.  
- **Member status (`member`)**: No items (e.g., `x` "Brand sticker") tied to membership in R17 (member: true).  
- **Birthday (`birthday`)**: No evidence for `c` ("Birthday card") in R17 (birthday: false), but untested for birthday: true.  

#### Cited Trajectory
- **R17**: Confirmed inclusion of `a`, `b`, `d`, `f` under conditions: `courier: true`, `first_order: true`, `gift_wrap: true`, `member: true`, `birthday: false`.  

> Note: This skill is provisional. A single trajectory cannot confirm universal rules. Further testing is required to validate exclusions (e.g., `c`, `e`, `x`, `y`) and attribute interactions (e.g., `gift_wrap`, `member`).
