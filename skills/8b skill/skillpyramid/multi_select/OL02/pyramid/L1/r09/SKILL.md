---
name: multi-select-ol02-r09
description: |
  Onboarding Section Selection Based on Employee Attributes with Reused Atomic Skills
---

**Skill: Onboarding Section Selection Based on Employee Attributes with Reused Atomic Skills**

**Supported Rules:**
1. **[reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and f]**  
   - *Evidence:* Extracted from original rules as shared atomic capability  
   - *Unresolved:* No conflicting evidence; delegated to specialized skill

2. **Onboarding Contact (b)** is always required.  
   - *Evidence:* Added in the trajectory, and submission succeeded.  
   - *Unresolved:* No conflicting evidence; always included.

3. **Equipment Handover (d)** is required regardless of company equipment status.  
   - *Evidence:* Added despite `company_equipment` being false.  
   - *Unresolved:* Policy may allow inclusion even if equipment is not issued.

4. **Referral Award (x)** and **Anniversary Benefit (y)** are always included.  
   - *Evidence:* Added in the trajectory, and submission succeeded.  
   - *Unresolved:* No policy constraints identified for these sections.

**Excluded Possibilities:**
- **Relocation Support (e)** is not required despite `support_requested` being true.  
  - *Evidence:* Not added in the trajectory.  
  - *Ruled Out:* Employee is not moving cities (`cross_city_move` is false), so relocation support is unnecessary.

**Unresolved Alternatives:**
- **Training Schedule (c)**:  
  - *Possibility:* Required due to `cohort_training` being true.  
  - *Untested:* Not added in the trajectory; policy may not link training schedules to cohort attendance.  

**Conclusion:**  
The trajectory confirms the inclusion of sections `b`, `d`, `x`, and `y` under the given conditions. Sections `c` and `e` remain unresolved, with `e` explicitly excluded by the `cross_city_move` fact. Conditional sections `a` and `f` are now delegated to the atomic skill `appointment-remote-access`.
