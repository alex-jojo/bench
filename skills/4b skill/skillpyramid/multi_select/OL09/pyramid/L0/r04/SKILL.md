---
name: multi-select-ol09-r04
description: |
  Supported Rules:
---

The trajectory includes sections **a (Appointment)**, **b (Onboarding contact)**, **c (Training schedule)**, and **y (Anniversary benefit)**, but the task failed. The correct required sections are **a, b, c, and d (Equipment handover)**. 

### Supported Rules:
- **cohort_training (true)** → **c (Training schedule)** is required.  
- **company_equipment (true)** → **d (Equipment handover)** is required.  
- **cross_city_move (true)** → **b (Onboarding contact)** is required to coordinate the move.  
- **normally_remote (false)** → **a (Appointment)** is required for the welcome letter.  

### Unresolved Cases:
- **support_requested (false)** → **e (Relocation support)** is not required, but **y (Anniversary benefit)** was added, which is unrelated to the employee’s move.  
- **d (Equipment handover)** was omitted, and **y** was added instead, violating the fixed policy that **company_equipment (true)** mandates **d**.  

### Untested Possibility:
The policy does not explicitly require **y (Anniversary benefit)** for new hires, so its inclusion is untested and likely incorrect.  

### Evidence-Ruled-Out:
**e (Relocation support)** is excluded because **support_requested (false)**, and the policy does not enforce it without a request.
