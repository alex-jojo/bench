---
name: multi-select-gb04-r12
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (based on R12, profile-16)
- **Item `b` (Cookies)**: Required when `gift_wrap` is true (observed in R12, but `gift_wrap` was false; uncertain if this is a rule or a mistake).  
- **Item `a` (Tea)**: Required when `first_order` is false (observed in R12, but `first_order` was false; tentative).  
- **Items `e` (Decorative ribbon)** and **`y` (Coaster)**: **Never required** when `gift_wrap` is false (R12 included them despite `gift_wrap`=false; likely incorrect).  
- **Items `d` (Tasting sample), `f` (Extra cushioning pad), `x` (Brand sticker)**: No evidence for inclusion or exclusion in this profile.  
- **Item `f` (Extra cushioning pad)**: Possibly required for `courier`=true (R12 had `courier`=true but omitted `f`; untested).  

#### Packing Procedure
1. Pack **`b` (Cookies)** if `gift_wrap` is true.  
2. Pack **`a` (Tea)** if `first_order` is false.  
3. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: include item `c` (Birthday card) if required]  
4. **Exclude** `e` and `y` when `gift_wrap` is false.  
5. Seal the box only when all required items are present and no others.  

#### Unresolved Uncertainties
- Whether `b` (Cookies) is tied to `gift_wrap` (R12 had `gift_wrap`=false but packed `b`; conflict).  
- Whether `f` (Extra cushioning pad) is required for `courier`=true (R12 omitted it).  
- No evidence for `d`, `x`, or `f` in this profile.  

**Observation**: R12's failure likely stemmed from including `c`, `e`, and `y` under conditions where they were not required (`birthday`=false, `gift_wrap`=false).
