---
name: multi-select-gb07-r01
description: |
  Provisional Skill: Gift Box Packing Rules
---

### Provisional Skill: Gift Box Packing Rules

#### Applicability Entries
- **a (Tea)**: Required if `member` is true.  
  *Evidence*: In R01, `member` was true, and "a" was packed.  
- **b (Cookies)**: Required if `member` is true.  
  *Evidence*: In R01, `member` was true, and "b" was packed.  
- **c (Birthday card)**: Required if `birthday` is true.  
  *Evidence*: In R01, `birthday` was false, and "c" was excluded.  
- **d (Tasting sample)**: Required if `courier` is true.  
  *Evidence*: In R01, `courier` was true, and "d" was packed.  
- **f (Extra cushioning pad)**: Always required.  
  *Evidence*: In R01, "f" was packed regardless of `gift_wrap` (false).  
- **e (Decorative ribbon)**: Unresolved.  
  *Uncertainty*: No evidence from R01.  
- **x (Brand sticker)**: Unresolved.  
  *Uncertainty*: No evidence from R01.  
- **y (Coaster)**: Unresolved.  
  *Uncertainty*: No evidence from R01.  

#### Packing and Sealing Procedure
1. **Pack** items based on the following rules:  
   - Always include `f` (Extra cushioning pad).  
   - Include `a` (Tea) and `b` (Cookies) if `member` is true.  
   - Include `d` (Tasting sample) if `courier` is true.  
   - Include `c` (Birthday card) only if `birthday` is true.  
2. **Seal** the box when it contains exactly the required items and no others.  

#### Unresolved Uncertainty
- **Items e, x, y**: No evidence from R01 to determine their inclusion conditions.  
- **Alternative explanations**:  
  - `f` might depend on `gift_wrap` or other attributes (e.g., `first_order`), but R01 shows it was included when `gift_wrap` was false.  
  - `a` and `b` could depend on `first_order` or `gift_wrap`, but R01’s `first_order` was false and `gift_wrap` was false.  
- **Tested constraints**:  
  - `c` is excluded when `birthday` is false (R01).  
  - `d` is excluded when `courier` is false (untested; no example).  

#### Cited Trajectory
- **R01**: Observes inclusion of `a`, `b`, `d`, and `f` under `member=true`, `courier=true`, and `birthday=false`.
