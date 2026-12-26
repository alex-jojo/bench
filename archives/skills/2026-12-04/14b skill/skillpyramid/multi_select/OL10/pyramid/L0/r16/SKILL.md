---
name: multi-select-ol10-r16
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions & Inclusion Rules**  
From trajectory **R16**, the successful draft included sections **a**, **b**, **d**, and **e**. These sections corresponded to:  
- **a**: Position and start date (always required).  
- **b**: Contact information (always required).  
- **d**: Handover method and date (required if `handover_method` and `handover_date` are provided).  
- **e**: Relocation contact and deadline (required when `cross_city_move` is **true**, regardless of `support_requested`).  

**Evidence for Inclusion**  
- `cross_city_move: true` triggered section **e** (relocation details).  
- `handover_method` and `handover_date` were explicitly provided, necessitating section **d**.  
- Sections **a** and **b** were included in all cases, suggesting they are **always required**.  

**Untested Possibilities**  
- Whether `company_equipment: true` or `cohort_training: true` requires additional sections (e.g., equipment details or training schedules). These flags were present in the work order but **not reflected** in the draft, implying they may not trigger sections in this policy.  

**Excluded Possibilities**  
- The absence of `support_requested: true` did **not** exclude section **e** (relocation details), confirming that `cross_city_move` alone determines its inclusion.  

**Alternative Explanations**  
- The lack of sections for `training_session` or `company_equipment` may reflect that these fields are either handled in non-catalog sections or are **not required** by policy unless additional conditions apply (e.g., `normally_remote: true`).  

**Summary**  
Include sections **a**, **b**, **d**, and **e** when:  
- `cross_city_move: true` (triggers **e**).  
- `handover_method` and `handover_date` are provided (triggers **d**).  
- Always include **a** and **b**.  

Further data is needed to confirm rules for `company_equipment` and `cohort_training`.
