---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

**Mandatory sections**:  
- **a** (position/start date) and **b** (contact info) are always required regardless of flags.  

**Conditional sections**:  
- **e** (relocation details) is required **only if** `cross_city_move=true`.  
- **c** (training details) is required **only if** `cohort_training=true`.  
- **d** (handover method/date) is required **only if** `company_equipment=true`.  
- **f** (access slot) is required **only if** `normally_remote=true`.  

**Exclusion rules**:  
- Sections not explicitly required by the above rules must be excluded, even if present in reference data.  
- Before writing any section, verify its conditional requirements against the work order flags using the policy rules.  

**Field accuracy**:  
- All fields for included sections must be populated directly from the current work order.  
- Duplicate sections are prohibited; each required section must appear exactly once.