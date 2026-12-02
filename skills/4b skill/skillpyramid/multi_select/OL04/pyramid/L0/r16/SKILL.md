---
name: multi-select-ol04-r16
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the following rules are supported:  
- **Sections a, b, and e are required** when:  
  - `cross_city_move` is true (employee is moving) and `support_requested` is true (relocation support needed).  
  - `normally_remote` is false (employee works on-site).  
  - `company_equipment` is true (equipment issued).  
  - `cohort_training` is false (no training required).  

**Evidence for inclusion**:  
- Section **a** (position/start date) is always required for employee details.  
- Section **b** (contact name/email) is universally required for communication.  
- Section **e** (relocation contact/deadline) is mandatory when `cross_city_move` and `support_requested` are true.  

**Untested possibility**:  
- Section **d** (handover method) is not included in the final draft, despite being present in the reference. This may indicate it is **not required** in this scenario, though the policy allows for alternative explanations (e.g., handover method is optional if `cross_city_move` is true but `handover_date` is already specified in another section).  

**Evidence for exclusion**:  
- Section **c** (training session) is excluded because `cohort_training` is false, aligning with the policy that training is only required when `cohort_training` is true.  

**Unresolved alternatives**:  
- The inclusion of **section d** (handover method) remains unverified, as the reference includes it but the final draft does not. This could depend on unobserved attributes (e.g., `handover_date` being explicitly provided elsewhere).  

**Applicability**:  
- The rules apply to this instance due to the specific flag values (`cross_city_move`, `support_requested`, `normally_remote`, `company_equipment`, and `cohort_training`).  
- The final draft’s correctness confirms that sections a, b, and e are required and correctly filled.  

**Trajectory reference**: Episode R16, steps 1–4, final draft.
