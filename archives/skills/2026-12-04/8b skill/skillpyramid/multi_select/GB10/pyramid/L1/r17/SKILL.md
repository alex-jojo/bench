---
name: multi-select-gb10-r17
description: |
  Gift-Packing Skill for Profile-27 with conditional item inclusion
---

## Gift-Packing Skill for Profile-27

### Applicability Rules
- **x (Brand sticker)**: Unresolved; no evidence in this case.  
- **y (Coaster)**: Unresolved; no evidence in this case.  

### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday` or `gift_wrap` is true | provides: conditional item selection]  
2. **Pack** each item in the conditional-item-inclusion output list using `pack(item)`  
3. **Seal** the box only after including all required items (no extras, no omissions).  

### Unresolved Cases
- **x (Brand sticker)** and **y (Coaster)**: No data in this trajectory to determine their inclusion conditions. May depend on other attributes (e.g., `member`, `courier`, or `first_order`), but this case does not provide evidence.  

### Cited Evidence
- **Trajectory R17**: Successful box includes `a`, `b`, `c`, `d`, `e`, `f` when `birthday` and `gift_wrap` are true.  
- **Untested Possibilities**:  
  - `x` and `y` might be conditionally required for `member` or `courier` attributes.  
  - `a` and `b` could be required regardless of `gift_wrap` in other scenarios.  
- **Rules Out**:  
  - `x` and `y` are not required when `birthday` and `gift_wrap` are true.  
  - Items like `d`, `e`, `f` are not required for `courier` alone.
