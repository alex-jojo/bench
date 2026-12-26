---
name: multi-select-gb02-r01
description: |
  Provisional Gift-Packing Skill for Profile-13
---

### Provisional Gift-Packing Skill for Profile-13

**Applicability Rules**  
- **a (Tea)**: Required when `first_order` is true (observed in this case).  
- **b (Cookies)**: Required when `first_order` is true (observed in this case).  
- **c (Birthday card)**: Required when `birthday` is true (omission here caused task failure).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (observed in this case).  
- **x (Brand sticker)**: Never required (first pack attempt earned 0 reward).  

**Packing and Sealing Procedure**  
1. Pack **a**, **b**, and **e** for this profile.  
2. Add **c** if `birthday` is true.  
3. Avoid **x** and other unneeded items.  
4. Seal the box only when all required items are included.  

**Unresolved Uncertainties**  
- No evidence confirms whether **a** and **b** are strictly tied to `first_order` or other attributes (e.g., `gift_wrap`).  
- No data rules out conditional requirements (e.g., `member` or `courier` affecting inclusion).  
- **d, f, y** are untested in this profile.  

**Observation Cited**  
- Trajectory **R01** shows task failure due to missing **c** (birthday card) and inclusion of **x** (unneeded item). Rewards confirm **a, b, e** as required and **x** as unneeded.  

This skill is provisional and must be validated against additional examples.
