---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy with strict conditional rules.
---
# Onboarding letter

## Applicability rules

**Policy guardrails:**
1. Only include sections explicitly mandated by the work order's attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Each section must be written exactly once in the draft; duplicate sections are strictly prohibited.
3. Before including any section, verify its required conditions against all five attributes using the policy rules below.

## Procedure

**Section inclusion rules:**
- **Always include:** Sections a (position/start date) and b (contact info) regardless of attributes.
- **Include if:** 
  - Section c (training details) when cohort_training=true
  - Section e (relocation details) when support_requested=true OR cross_city_move=true
  - Section f (access slot) when normally_remote=true
- **Exclude if:** Equipment-related sections (d) when company_equipment=false
- **Never include:** Sections not explicitly mandated by the work order's attributes (e.g., referral_code, benefit sections).

**Execution:**
1. Evaluate all five attributes against the policy rules.
2. Write sections in append order using `write_section()`, ensuring no duplicates.
3. Submit via `submit()` when all required sections are correctly included once.