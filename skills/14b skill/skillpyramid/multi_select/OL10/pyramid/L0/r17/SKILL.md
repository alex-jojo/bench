---
name: multi-select-ol10-r17
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is true but `support_requested` is false, **Relocation support (e)** is not required. Other sections like **Training schedule (c)** (if `cohort_training` is true) and **Equipment handover (d)** (if `company_equipment` is true) must be included. **Remote access (f)** may be required if `normally_remote` is true, but this was untested in this case.

**Evidence:**  
- Trajectory R17 added **e** (Relocation support) despite `support_requested` being false, which the policy likely ruled out. The task failed, indicating **e** was incorrect.  
- `cohort_training` and `company_equipment` were true, implying **c** and **d** should be required, but they were not added.  
- **a** (Appointment) was added and rewarded, but **b** (Onboarding contact) and **f** (Remote access) were untested.  

**Unresolved Alternatives:**  
- Whether **f** (Remote access) is required when `normally_remote` is true remains untested.  
- The role of **b** (Onboarding contact) in this context is unclear from the evidence.  

**Applicability:**  
This rule applies to cases where relocation support is explicitly not requested, but other conditions (training, equipment, remote work) are present. Alternative explanations (e.g., policy exceptions) cannot be ruled out without further data.
