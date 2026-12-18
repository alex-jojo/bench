---
name: multi-select-ol03-r15
description: |
  **Skill:**
---

**Skill:**  
When an employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`), the required sections are **"Appointment" (a)** and **"Referral award" (x)**. The inclusion of **"Anniversary benefit" (y)** remains unresolved, as the employee is new and no anniversary eligibility is stated. The evidence rules out **"Equipment handover" (d)** and **"Relocation support" (e)** due to the company not issuing equipment (`company_equipment = false`) and the absence of explicit policy linking relocation support to the "Referral award" section.  

**Applicability:**  
- **"Appointment" (a)** is always required for onboarding.  
- **"Referral award" (x)** may depend on unverified referral status (untested).  
- **"Anniversary benefit" (y)** is untested but included in the trajectory.  
- **"Relocation support" (e)** and **"Remote access" (f)** are excluded due to conflicting facts.  

**Unresolved:**  
The inclusion of "Referral award" (x) and "Anniversary benefit" (y) lacks explicit policy justification in the given facts, leaving alternative explanations untested.

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
