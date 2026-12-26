---
name: multi-select-gb06-r20
description: |
  Skill: Gift Box Packing Rules for Profile-09 with reuse of gift-wrap-decorative-ribbon
---

### Skill: Gift Box Packing Rules for Profile-09

#### Applicability Rules
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  - *Evidence:* In trajectory R20, `birthday` is true, and the box includes `c` (rewarded). No conflicting examples.  
- **Item `e` (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: evaluating gift_wrap status | provides: e inclusion logic]  
  - *Evidence:* In trajectory R20, `gift_wrap` is true, and the box includes `e` (rewarded). No conflicting examples.  
- **Items `a` (Tea) and `b` (Cookies):** Required **if** `gift_wrap` is true.  
  - *Evidence:* In trajectory R20, `gift_wrap` is true, and the box includes `a` and `b` (rewarded). No conflicting examples.  
- **Items `d`, `f`, `x`, `y`:** No evidence of inclusion or exclusion in this profile.  
  - *Unresolved:* May depend on untested attributes (e.g., `member`, `first_order`, `courier`).  

#### Packing & Sealing Procedure
1. **Pack items** `a`, `b`, and `c` if `gift_wrap` is true.  
2. **Pack item `c`** if `birthday` is true.  
3. **Seal** the box only after including all required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items `d`, `f`, `x`, `y`:** No historical examples confirm or deny their inclusion rules.  
- **Overlaps:** Could `a`/`b` depend on both `gift_wrap` and `birthday`? Untested.  
- **Exclusions:** Could `c` or `e` be excluded if `gift_wrap` is true but other attributes differ? Untested.  

#### Cited Evidence
- **Trajectory R20:**  
  - `birthday` = true, `gift_wrap` = true, and the box includes `a`, `b`, `c`, `e` (all rewarded).  
  - No failed attempts with identical attributes to contradict these rules.
