---
name: multi-select-ol08-r20
description: |
  **Skill:**
---

**Skill:**  
Based on the trajectory, the supported rules are:  
1. **"a" (Appointment)** is required for all onboarding workflows.  
2. **"b" (Onboarding contact)** is required when an employee is moving cities (cross_city_move = true).  
3. **"c" (Training schedule)** is required if cohort_training = true.  
4. **"f" (Remote access)** is required if normally_remote = true.  

**Exclusions:**  
- **"d" (Equipment handover)** is not required when company_equipment = false.  
- **"e" (Relocation support)** is not required if support_requested = false, despite cross_city_move = true.  
- **"x" (Referral award)** and **"y" (Anniversary benefit)** are unrelated to the recorded conditions.  

**Unresolved Alternatives:**  
- The policy may allow "e" if relocation support is implicitly needed for cross-city moves, but the evidence here rules out this possibility due to support_requested = false.  
- "d" could be required if equipment is needed for remote work, but the fact explicitly states company_equipment = false.  

**Trajectory Evidence:**  
- Adding "a", "b", and "f" was rewarded (steps 1, 2, 5).  
- Adding "c" was not attempted, but its inclusion would align with cohort_training = true.  
- "d", "e", "x", and "y" were added but did not contribute to task success, indicating they are untested or irrelevant.  

**Outcome:**  
The task failed due to incorrect additions ("d", "e", "x", "y"), but the correct sections ("a", "b", "c", "f") were partially implemented. This highlights the need to prioritize facts like cohort_training, normally_remote, and cross_city_move while excluding irrelevant sections.
