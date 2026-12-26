---
name: multi-select-gb06-r19
description: |
  Skill: Gift Box Packing for Birthday Occasions with Reuse of Gift Wrap Rule
---

### Skill: Gift Box Packing for Birthday Occasions

#### Applicability Rules
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In trajectory R19, `birthday` is true, and `c` is included in the sealed box.  
- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  *Evidence:* This rule reuses the canonical `gift-wrap-decorative-ribbon` skill to ensure consistency with shared logic.  
- **Items `a` (Tea) and `b` (Cookies):** Unresolved.  
  *Uncertainty:* Both are included in R19, but their inclusion conditions are not tied to any attributes. They may be standard items or depend on untested rules (e.g., `member` or `first_order`).  
- **Items `d`, `f`, `x`, `y`:** Not required in this profile.  
  *Evidence:* Absent from the sealed box in R19, and no attributes suggest their inclusion.  

#### Packing & Sealing Procedure
1. Pack `c` (Birthday card) if `birthday` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: include e]  
3. Pack `a` (Tea) and `b` (Cookies) as standard items (untested rule).  
4. Seal the box after confirming all required items are included.  

#### Unresolved Uncertainties
- **Items `a` and `b`:** Their inclusion may depend on attributes not observed in R19 (e.g., `member` or `first_order`).  
- **Item `e`:** While `gift_wrap` now drives its inclusion via the shared skill, other scenarios (e.g., `birthday` true) may require further testing.  
- **Items `d`, `f`, `x`, `y`:** Absence in R19 does not confirm they are never required; they may depend on other attributes not present in this profile.  

#### Cited Evidence
- **Trajectory R19:** `birthday` = true, `gift_wrap` = false, and the sealed box includes `a`, `b`, `c`, `e`.  
- **Excluded Possibility:** `gift_wrap` does not trigger `e` (since `e` is included despite `gift_wrap` = false), but this is now handled by the shared skill's logic.
