---
name: multi-select-ol06-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the following rules are supported:  
- **Section a (Position & Start Date)** is always required, as it contains foundational employee details (position, start date).  
- **Section b (Contact Info)** is always required, as it includes critical contact information (name, email).  
- **Section d (Handover)** is required when `handover_method` and `handover_date` are provided in the work order (e.g., "courier delivery," "2027-11-19").  
- **Section e (Relocation)** is required when `support_requested` is true, regardless of `cross_city_move` (e.g., "Chris Lane," "2027-11-29").  

**Unresolved Alternatives**:  
- **Section c (Training)** is not included in the final draft despite `cohort_training` being true (e.g., "TR-8158," "2027-11-25"). This suggests a potential policy gap: the evidence rules out that `cohort_training` always requires section c, but the policy’s criteria for section c are unclear. Alternative explanations include:  
  - Section c may be optional if `company_equipment` is true (as in this case).  
  - The task_success failure may indicate a missing section, not a policy rule.  

**Evidence Cited**:  
- **Included Sections**: Sections a, b, d, e were added with correct field values (e.g., `support_requested` → section e).  
- **Excluded Section**: Section c was omitted, despite `cohort_training` being true.  
- **Trajectory ID**: R17, steps 1–4 (sections a–e), and submission.  

**Note**: The policy’s criteria for section c remain unresolved, as the trajectory does not confirm whether `cohort_training` always requires it.
