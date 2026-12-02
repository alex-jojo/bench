---
name: multi-select-gb03-r15
description: |
  Skill: Gift Box Packing Conditions
---

### Skill: Gift Box Packing Conditions

#### Applicability Rules
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* Trajectory R15's order had `birthday: true`, but the final box lacked `c`, leading to `task_success: false`. This implies `c` is required for birthdays.  
- **Item `a` (Tea) and `b` (Cookies):** Always required.  
  *Evidence:* Both were packed in R15 (rewarded 1) and are included in all successful boxes (unseen but implied by policy).  
- **Item `d` (Tasting sample):** Required **if** `gift_wrap` is false.  
  *Evidence:* R15's `gift_wrap: false` and `d` was packed (rewarded 1). If `gift_wrap` were true, `d` would be excluded.  
- **Item `x` (Brand sticker):** Not required in this profile (`birthday: true`, `gift_wrap: false`).  
  *Evidence:* Packed in R15 but rewarded 0, indicating it was unnecessary. May be required under other conditions (e.g., `member: true` and `gift_wrap: true`).  
- **Items `e`, `f`, `y`:** Unresolved.  
  *Evidence:* Not packed in R15, but their inclusion conditions depend on untested profiles (e.g., `gift_wrap: true`, `first_order: true`).  

#### Packing & Sealing Procedure
1. Pack `a` (Tea) and `b` (Cookies) first (always required).  
2. If `gift_wrap` is false, pack `d` (Tasting sample).  
3. If `birthday` is true, pack `c` (Birthday card).  
4. Avoid packing `x`, `e`, `f`, or `y` unless their conditions are confirmed.  
5. Seal only when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **Item `x`:** May be required under conditions like `member: true` and `gift_wrap: true` (not tested in R15).  
- **Items `e`, `f`, `y`:** No evidence in R15 to determine their inclusion rules.  

#### Cited Evidence
- Trajectory R15: `birthday: true`, `gift_wrap: false`, `member: true`, `first_order: false`.  
- Final box lacked `c`, leading to `task_success: false`.  
- `x` was packed but rewarded 0, indicating it was unnecessary in this profile.
