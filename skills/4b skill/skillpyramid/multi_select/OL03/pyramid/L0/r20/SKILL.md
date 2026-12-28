---
name: multi-select-ol03-r20
description: |
  The trajectory demonstrates that the required sections for this onboarding work order are **\"Onboarding contact\" (b)**, **\"Equipment handover\" (d)**, and **\"Relocation support\" (e)**. The evidence establishes:
---

The trajectory demonstrates that the required sections for this onboarding work order are **"Onboarding contact" (b)**, **"Equipment handover" (d)**, and **"Relocation support" (e)**. The evidence establishes:  
- **"Relocation support" (e)** is required because the employee has requested relocation support (support_requested = true).  
- **"Equipment handover" (d)** is required because company_equipment = true.  
- **"Onboarding contact" (b)** is implied by the need to coordinate a welcome letter for a new employee, though the policy does not explicitly tie this to the facts.  

**Un-tested possibilities**:  
- **"Appointment" (a)** was added but is not directly supported by the facts (no mention of scheduling).  
- **"Remote access" (f)** is irrelevant since the employee works on-site (normally_remote = false).  
- **"Referral award" (x)** has no basis in the request.  

**Evidence rules out**:  
- **"Training schedule" (c)** is unnecessary as cohort_training = false.  
- **"Anniversary benefit" (y)** is unrelated to the scenario.  

The draft failed because it included unrequired sections (a, f, x) and omitted required ones (b, d, e). The correct sections are **b, d, e**.
