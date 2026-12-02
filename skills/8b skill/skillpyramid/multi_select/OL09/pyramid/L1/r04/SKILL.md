---
name: multi-select-ol09-r04
description: |
  Section Inclusion Rules Based on Attributes with Reused Foundational Sections
---

# Section Inclusion Rules Based on Attributes

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections for consistency.

## When to Use
- When generating an onboarding letter where sections depend on employee attributes like `cohort_training` or `cross_city_move`.
- Always includes sections a and b through reuse.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for all sections, including always-required sections a and b.

## Workflow
[reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]

1. **Section c** (Training Session & Date): Required if `cohort_training` is true.  
   - Write section "c" with training details when `cohort_training` = true.  
   - Exclude section "c" when `cohort_training` = false.  

2. **Sections d and e** (Handover Details & Relocation Info): Required if `cross_city_move` is true.  
   - Write sections "d" and "e" with relocation details when `cross_city_move` = true.  
   - Exclude sections "d" and "e" when `cross_city_move` = false.  

3. **Section e** (Relocation Info): Note that `support_requested` = false does not explicitly affect inclusion, per policy.  

4. **Section d** (Handover Details): Include even if `handover_date` precedes `start_date`, as no policy rule prohibits this.  

## Verification
- Confirm sections a and b are included via reuse with correct values.  
- Validate conditional sections c, d, e appear exactly once when their triggers are true.  
- Ensure no duplicates or missing sections.  

## Constraints / Guardrails
- Reuse of sections a and b is mandatory; cannot be omitted.  
- Conditional sections must follow exact attribute triggers.  
- No policy rules govern `support_requested`'s effect on section e.  

## Output
- Onboarding letter with sections a (via reuse), b (via reuse), and conditional sections c, d, e as per attribute values.
