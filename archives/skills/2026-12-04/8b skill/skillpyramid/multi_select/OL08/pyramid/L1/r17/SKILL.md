---
name: multi-select-ol08-r17
description: |
  Determines conditional sections for onboarding letters using shared foundational sections
---

# Conditional Section Inclusion Rules  

## Purpose  
Adds task-specific sections to the onboarding letter foundation provided by always-required-sections.  

## When to Use  
When generating an onboarding letter with attribute-based conditional sections.  

## Inputs / Expected Context  
- employee's position  
- start date  
- contact name  
- email address  
- cohort_training (boolean)  
- normally_remote (boolean)  
- cross_city_move (boolean)  
- support_requested (boolean)  
- company_equipment (boolean)  

## Workflow  
[reuse skill: always-required-sections | when: foundation provided | provides: position/start date and contact info]  
1. If `cohort_training` is true, write section "c" with training session and date fields  
2. If `normally_remote` is true, write section "f" with access slot fields  
3. If `cross_city_move` is true and `support_requested` is true, write section "e" with relocation contact and deadline fields  
4. If `cross_city_move` is true, write section "d" with handover method and date fields  

## Verification  
Confirm:  
1. Foundation sections a/b are present via reuse with correct fields  
2. Conditional sections (c, d, e, f) are included based on attribute values  
3. No duplicate sections exist in the draft  

## Constraints / Guardrails  
- Exactly one copy of always-required-sections must be reused  
- Conditional sections must follow attribute-based rules  
- No section may appear more than once  
- Field values must match reference data  

## Output  
Onboarding letter with mandatory foundation sections a/b and conditional sections c/d/e/f based on employee attributes
