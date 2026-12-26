---
name: multi-select-ol08-r12
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Equipment Handover (d)** is required when `company_equipment` is true. This is confirmed by the trajectory, as the employee was issued equipment, and section `d` was added and rewarded.  
- **Appointment (a)** and **Onboarding Contact (b)** are likely standard for all new hires, as they were added and rewarded without explicit conditional evidence.  

**Unresolved Cases:**  
- **Referral Award (x)** was added in this case (`cross_city_move` is true), but the policy explicitly warns against assuming section applicability based on names. This could be an untested possibility (e.g., `cross_city_move` → `x`) or a standard inclusion unrelated to the facts.  
- **Anniversary Benefit (y)** was added despite no mention of an anniversary in the request. This remains unexplained and untested.  

**Excluded Possibilities:**  
- **Relocation Support (e)** was not added, even though `cross_city_move` is true. The evidence rules out a direct dependency between `cross_city_move` and `e` in this instance (as the employee did not request support, and `e` was not included).  
- **Training Schedule (c)** was not added, despite `cohort_training` being true. This suggests `c` is not required under the current policy, even if training is involved.  

**Trajectory Citations:**  
- Sections `a`, `d`, and `b` were rewarded in steps 1, 3, and 4, respectively.  
- Sections `x` and `y` were rewarded in steps 2 and 5, though their alignment with facts remains unresolved.  

**Conclusion:**  
Stick to confirmed rules (e.g., `company_equipment` → `d`) and avoid assuming section applicability based on names alone. Treat `x` and `y` as unresolved until further evidence is available.
