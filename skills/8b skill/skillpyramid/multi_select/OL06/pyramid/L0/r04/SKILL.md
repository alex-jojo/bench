---
name: multi-select-ol06-r04
description: |
  Provisional Skill: Onboarding Section Selection Rules
---

### Provisional Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Appointment (a)** is always required.  
   - *Evidence:* Added first, accepted, and included in the successful draft.  
   - *Applicability:* Mandatory regardless of other conditions.  

2. **Remote Access (f)** is required if the employee usually works remotely (`normally_remote = true`).  
   - *Evidence:* Added and accepted, aligning with `normally_remote = true`.  

3. **Referral Award (x)** and **Anniversary Benefit (y)** are always included.  
   - *Evidence:* Added and accepted in all steps, suggesting default inclusion.  

**Unresolved Alternatives:**  
- **Relocation Support (e)**:  
  - *Untested Possibility:* May be added if `support_requested = true` or `cross_city_move = true`.  
  - *Evidence Rules Out:* In this case, `support_requested = false` and `cross_city_move = false`, yet `e` was added. This suggests the policy may allow `e` under other conditions (e.g., company policy override), but the trajectory does not clarify this.  

**Key Takeaway:**  
The draft includes sections `a`, `f`, `x`, and `y` as mandatory or default. Section `e` is an untested possibility, as its inclusion contradicts the stated conditions. Future cases requiring `e` must validate whether it depends on additional factors beyond `support_requested` and `cross_city_move`.
