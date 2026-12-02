---
name: multi-select-ol08-r09
description: |
  Manages conditional onboarding letter sections while reusing foundational mandatory sections
---

# Onboarding Letter Conditional Sections  
**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required via reuse  
   - *Evidence:* Delegated to always-required-sections skill  
   - *Validation:* Confirmed through reuse reference  

2. **Section "b" (Contact Details):** Always required via reuse  
   - *Evidence:* Delegated to always-required-sections skill  
   - *Validation:* Confirmed through reuse reference  

3. **Section "e" (Relocation Info):** Required if `cross_city_move` is true  
   - *Evidence:* Included when cross_city_move: true  
   - *Rules Out:* Not dependent on support_requested  

## Purpose
Handles conditional section inclusion in onboarding letters while reusing foundational mandatory sections from always-required-sections.

## When to Use
When generating onboarding letters for employees with varying attributes (remote work, relocation, equipment needs).

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- normally_remote (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- company_equipment (boolean)
- cohort_training (boolean)

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: position and start date, contact info]
1. Write section "e" with relocation fields if `cross_city_move` is true
2. Write section "d" with remote work setup fields if `normally_remote` is true
3. Write section "c" with equipment/training fields if `company_equipment` or `cohort_training` is true

## Verification
Confirm:
1. Sections a and b are properly delegated to always-required-sections
2. Conditional sections e, d, and c are included exactly once when their attributes are true
3. All fields match reference data with no extra or missing sections

## Constraints / Guardrails
- Sections must be included exactly once
- Field values must match reference data
- Conditional logic for sections e, d, and c must follow attribute rules
- Reuse reference must be used for sections a and b
- No direct implementation of sections a and b
