---
name: multi-select-ol10-r18
description: |
  **Skill:**
---

**Skill:**  
Based on the trajectory, the required sections depend on the facts:  
- **"c" (Training schedule)** is required when `cohort_training` is true (confirmed by the initial request).  
- **"e" (Relocation support)** is required when `support_requested` is true (explicitly stated).  
- **"a" (Appointment)** and **"b" (Onboarding contact)** are likely required for standard onboarding.  
- **"d" (Equipment handover)** is required when `company_equipment` is true.  
- **"f" (Remote access)** is unnecessary here since `normally_remote` is false.  
- **"y" (Anniversary benefit)** is an untested possibility with no evidence to justify inclusion.  

The trajectory omitted **"c"** and **"e"**, leading to task failure. **"y"** was added without justification, while **"f"** was included despite being irrelevant. The policy rules are:  
- **Always apply:** "a", "b", "d" (based on standard onboarding and equipment issuance).  
- **Conditionally apply:** "c" (cohort training), "e" (relocation support).  
- **Never apply:** "f", "y" (no evidence supports them).  

Unresolved: Whether "f" is required if the employee is moving, but the evidence does not clarify this.
