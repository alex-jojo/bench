# Onboarding Section Selector

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include section "a" (Appointment) as a mandatory requirement
2. Add section "b" (Onboarding contact) when support_requested is true
3. Add section "e" (Relocation support) when support_requested is true regardless of cross_city_move status
4. Exclude sections not explicitly mandated by policy

## Retrieved Lessons
- The mandatory "a" section is always required through appointment-requirement
- Section "b" is required when support_requested is true
- Section "e" is required when support_requested is true, even without cross_city_move
- Sections "x" and "y" are not required in this scenario as they depend on additional conditions not met

## Execution Checklist
- Add "a" (Appointment) first as mandatory
- Add "b" (Onboarding contact) due to support_requested = true
- Add "e" (Relocation support) due to support_requested = true
- Verify no other sections are added based on policy dependencies

## Cautions
- Do not add sections based on names alone
- Verify policy dependencies for each section
- Handle relocation support requests without cross-city moves by including "e"
- Avoid adding unproven sections like "x" or "y" without explicit policy justification

Current observations and environment feedback always override this skill.