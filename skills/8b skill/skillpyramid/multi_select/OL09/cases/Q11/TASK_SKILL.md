# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in an onboarding letter based on employee attributes and catalog policies, ensuring correct field values from reference material.

## Possible Strategies
1. Reuse always-required sections a and b for foundational data
2. Add conditional sections based on attribute combinations:
   - Include section F (Access Slot) if normally_remote is true
   - Include section E (Equipment) if company_equipment is true
   - Include section D (Relocation Support) only if support_requested is true and cross_city_move is true

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Info) via reuse
- Section F (Access Slot) is required when normally_remote is true
- Section E (Equipment) is required when company_equipment is true
- Section D (Relocation Support) requires both cross_city_move and support_requested to be true

## Execution Checklist
1. Verify reference data contains required fields for sections a and b
2. Check if normally_remote is true → write section F with access_slot field
3. Check if company_equipment is true → write section E with benefit_name field
4. Check if support_requested is true and cross_city_move is true → write section D with relocation details
5. Confirm no duplicate sections in draft
6. Call submit() only when all required sections have correct fields

## Cautions
- Do not include sections not covered by policy rules
- Ensure field values exactly match reference data
- Avoid adding sections when their conditions are not met
- The letter must contain exactly one copy of each required section

Current observations and environment feedback always override this skill.