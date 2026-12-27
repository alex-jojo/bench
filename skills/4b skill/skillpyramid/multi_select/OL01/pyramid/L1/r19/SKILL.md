---
name: multi-select-ol01-r19
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that **cohort_training** (true) and **normally_remote** (true) directly justify sections **c** ("Training schedule") and **f** ("Remote access"). The employee's **cross_city_move** (true) and **support_requested** (false) create a conflict: relocation support (**e**) is untested (no policy rule explicitly ties cross_city_move to e), but **support_requested** rules out e. **Referral award** (**x**) and **Anniversary benefit** (**y**) are untested possibilities, as no facts link them to the scenario. **Equipment handover** (**d**) is required by **company_equipment** (true), but the trajectory omitted it, leading to an incomplete submission.  

**Supported Rules:**  
- **c** and **f** apply due to cohort_training and normally_remote.  
- **d** is required by company_equipment, but the trajectory failed to include it.  

**Unresolved Alternatives:**  
- **e** (Relocation support) is untested: cross_city_move might imply it, but support_requested (false) rules it out.  
- **x** and **y** are untested and not supported by evidence.  

**Conclusion:**  
Sections **a**, **c**, **d**, and **f** are required. The trajectory incorrectly included **e**, **x**, and **y**, and missed **d**, resulting in a failed task.

# Multi-Select Onboarding Sections

## Purpose
Delegate section selection based on employee facts using a reusable onboarding requirements skill.

## When to Use
When determining required sections for an onboarding work order based on employee attributes.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)
- start_date (date)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote, and start_date | provides: sections a, c, d, f]

## Verification
Confirm that sections a, c, d, and f are included in the final draft and that e, x, y are excluded.

## Constraints / Guardrails
- Only add sections explicitly required by the facts.
- Do not include sections for untested possibilities.
- Ensure the reuse reference correctly delegates to the onboarding-requirements skill.

## Output
A complete set of required sections (a, c, d, f) with no extraneous additions.
