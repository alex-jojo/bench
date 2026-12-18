---
name: multi-select-gb03-r10
description: |
  Skill: Gift Box Packing for Gift Wrapping Orders with Conditional Items
---

### Skill: Gift Box Packing for Gift Wrapping Orders with Conditional Items

**Applicability Rules**  
- **a (Tea)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **e (Decorative ribbon)**: Added when `gift_wrap` is true (via reuse).  
- **f (Extra cushioning pad)**: Added when `courier` is true (via reuse).  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **x (Brand sticker)**: Untested; no evidence of inclusion or exclusion.  
- **y (Coaster)**: Untested; no evidence of inclusion or exclusion.  

**Procedure**  
1. If `gift_wrap` is true, pack `a`, `b`, and `d`.  
2. [reuse skill: conditional-include-e-f | when: `gift_wrap` is true or `courier` is true | provides: conditional inclusion of `e` and `f`]  
3. Seal the box after confirming all required items are included.  

**Unresolved Cases**  
- **x, y**: No evidence to determine inclusion conditions.  
- **c**: Absence in this case (birthday: false) does not rule out inclusion in other scenarios (e.g., `birthday` true or other attributes).  

**Citations**  
- Trajectory R10: `gift_wrap` is true, and the box includes `a`, `b`, `d`, `e` (via reuse), and `f` (via reuse) if `courier` is true.  
- No conflicting evidence in this single example.  

**Notes**  
- This skill is provisional and applies only to the observed conditions in R10.  
- Other attributes (e.g., `member`, `first_order`) may influence inclusion in untested cases.
