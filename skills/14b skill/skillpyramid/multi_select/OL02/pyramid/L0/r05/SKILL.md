---
name: multi-select-ol02-r05
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `support_requested` is true, include **section e (Relocation support)**. When `company_equipment` is true, include **section d (Equipment handover)**. **Section a (Appointment)** is always required for onboarding. Sections c (Training schedule) and f (Remote access) are not required here, as `cohort_training` is false and `normally_remote` is false, respectively.

**Evidence:**  
- **Inclusion of e:** The employee requested relocation support (`support_requested = true`), which directly triggers section e.  
- **Inclusion of d:** The company issues equipment (`company_equipment = true`), which mandates section d.  
- **Inclusion of a:** Section a ("Appointment") was rewarded in the trajectory, suggesting it is universally required.  
- **Exclusion of c:** `cohort_training = false` rules out section c (Training schedule).  
- **Exclusion of f:** `normally_remote = false` implies no need for remote access (section f).  

**Unresolved Alternatives:**  
- The policy does not specify whether section b ("Onboarding contact") is required. Its applicability remains untested.  
- The example submission failed due to missing e and d, but the reward for adding a suggests it was correct.  

**Trajectory Citations:**  
- Step 1: Adding `a` was rewarded (observation.reward = 1).  
- Outcome: Task failed due to missing e and d.  

**Applicability:**  
This rule applies to onboarding work orders where `support_requested` or `company_equipment` are true. Alternative explanations (e.g., section b being required) are not ruled out by the evidence.
