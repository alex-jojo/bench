---
name: multi-select-ol06-r16
description: |
  Provisional Skill: Onboarding Section Selection Based on Employee Attributes
---

### Provisional Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules:**  
1. **Appointment (a)** is required when the employee is moving from another city (`cross_city_move = true`).  
   - *Established by the reward for adding "a" (reward=1).*  
2. **Training schedule (c)** is required when the employee attends cohort training (`cohort_training = true`).  
   - *Established by the reward for adding "c" (reward=1).*  

**Unresolved Alternatives:**  
- **Equipment handover (d)**: The company issues equipment (`company_equipment = true`), but adding "d" was rewarded 0. This suggests a policy conflict or untested rule (e.g., equipment handover may not be required if relocation support is not requested).  
- **Relocation support (e)**: The employee is moving (`cross_city_move = true`) but has not requested support (`support_requested = false`). Adding "e" was rewarded 1, but the policy may require it only if support is requested, or it may be optional for cross-city moves.  
- **Remote access (f)**: The employee works on-site (`normally_remote = false`), but adding "f" was rewarded 1. This could indicate an untested policy allowing remote access for all employees, or it may be a false positive.  
- **Referral award (x)** and **Anniversary benefit (y)**: No explicit rules link these to the facts. Their inclusion (rewarded for "x" and 0 for "y") reflects untested possibilities.  

**Evidence Rules Out:**  
- **Relocation support (e)**: The employee’s lack of support request (`support_requested = false`) may rule out "e" if the policy requires explicit requests.  
- **Anniversary benefit (y)**: No evidence of tenure or eligibility criteria in the facts, making "y" likely unnecessary.  

**Conclusion:**  
The trajectory confirms "a" and "c" are required. Other sections (d, e, f, x, y) are untested or conflicting with the policy. The task failure highlights the need to align section selection strictly with fact-based rules, avoiding assumptions about unlisted conditions.
