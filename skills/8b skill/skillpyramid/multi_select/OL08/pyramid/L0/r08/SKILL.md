---
name: multi-select-ol08-r08
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Skill: Onboarding Section Selection Based on Employee Attributes**  
**Supported Rules:**  
1. **Relocation Support (e):** Required when `cross_city_move` or `support_requested` is true.  
   - *Evidence:* The employee is moving from another city (`cross_city_move = true`) and requested relocation support (`support_requested = true`).  
   - *Outcome:* Section `e` was correctly added.  

2. **Equipment Handover (d):** Required when `company_equipment` is true.  
   - *Evidence:* The company will issue equipment (`company_equipment = true`).  
   - *Outcome:* Section `d` was omitted, leading to an untested possibility.  

3. **Remote Access (f):** Required when `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely (`normally_remote = true`).  
   - *Outcome:* Section `f` was omitted, leading to an untested possibility.  

4. **Appointment (a):** Likely required by default for onboarding.  
   - *Evidence:* The initial step added `a` with a reward, but no explicit policy links it to facts.  
   - *Outcome:* Section `a` was included, but its necessity is unresolved.  

**Unresolved Alternatives:**  
- **Section `x` (Referral Award):** Added despite no evidence linking it to the facts.  
  - *Untested Possibility:* May be optional or context-dependent.  
- **Section `y` (Anniversary Benefit):** Added for a new employee, which contradicts typical policy (anniversary benefits apply to existing employees).  
  - *Evidence Rules Out:* Irrelevant to the new hire’s start date.  

**Key Takeaway:**  
The trajectory included unnecessary sections (`x`, `y`) and missed required ones (`d`, `f`). Future tasks should prioritize `d` and `f` for remote work and equipment, while verifying the necessity of `a`, `x`, and `y` based on explicit policies.
