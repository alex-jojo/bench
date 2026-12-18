---
name: multi-select-gb07-r09
description: |
  Gift Box Packing Skill (Provisional)
---

```markdown
# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **a (Tea):** Required when `first_order` is true (profile-22).  
- **b (Cookies):** Required when `first_order` is true (profile-22).  
- **c (Birthday card):** Never required (ruled out by profile-22, where `birthday` is false and the item was excluded).  
- **d (Tasting sample):** Required when `courier` is true (profile-22).  
- **e (Decorative ribbon):** Untested; may depend on `gift_wrap` (which is false here).  
- **f (Extra cushioning pad):** Required when `courier` is true (profile-22).  
- **x (Brand sticker):** Untested; may depend on `member` status (true here).  
- **y (Coaster):** Untested; may depend on `gift_wrap` (false here).  

## Packing & Sealing Procedure
1. Pack items based on the following order:  
   - `courier` → include `d` (tasting sample) and `f` (cushioning pad).  
   - `first_order` → include `a` (tea) and `b` (cookies).  
2. Seal the box only after confirming all required items are included.  

## Unresolved Uncertainties
- **e (Decorative ribbon):** No evidence in profile-22 to confirm or deny its inclusion condition.  
- **x (Brand sticker) and y (Coaster):** Potential dependencies on `member` or `gift_wrap` remain untested.  
- **c (Birthday card):** Excluded in profile-22 (`birthday` false), but no other examples exist to confirm a "never" rule.  

## Evidence Cited
- **Profile-22 (R09):** Packed `d`, `b`, `a`, and `f` under `first_order` = true, `courier` = true, and `gift_wrap` = false. Task failed, suggesting missing or extra items, but no correct box data is available for comparison.  
``` 

This skill is provisional and must be validated against additional trajectories.
