---
name: multi-select-gb11-r11
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R11, birthday=true, gift_wrap=true, first_order=false, member=false, courier=false)
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **a (Tea)** and **b (Cookies)**: Included in this profile but no attribute directly links them to this configuration. Their inclusion may depend on untested conditions (e.g., `first_order` or `member` status).  
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker), y (Coaster)**: Not included in this profile. No evidence rules them out for this configuration, but they are not required here.  

#### Packing and Sealing Procedure
1. Pack `c` (Birthday card) if `birthday` is true.  
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
3. Pack `a` (Tea) and `b` (Cookies) as observed in this profile, though their inclusion may depend on unresolved conditions.  
4. Seal the box only after all required items are packed.  

#### Uncertainties
- **Unresolved**: The role of `a` (Tea) and `b` (Cookies) in this configuration is untested. They may be part of a default set for `gift_wrap=true` or influenced by other attributes (e.g., `first_order`).  
- **No evidence**: Other items (d, f, x, y) are not ruled out for this profile but are not required here.  

> Note: This skill is provisional and based on a single successful trajectory (R11). Additional examples are needed to confirm or refine these rules.
