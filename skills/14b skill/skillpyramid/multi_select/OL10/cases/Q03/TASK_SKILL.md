# Conditional Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters for new employees by evaluating work order flags to determine required sections, ensuring mandatory inclusions and conditional dependencies are respected.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Include section d (handover method/date) when company_equipment = true
3. Exclude sections not triggered by flag states or reference data
4. Verify all required fields are populated from work order reference data
5. Submit only when all required sections are correctly included once

## Retrieved Lessons
- Always include sections a and b regardless of flags (conditional-onboarding-section-inclusion)
- Include section d when company_equipment is true (multi-select-ol10-r03, multi-select-ol10-r13)
- Exclude sections e (relocation) and f (access slot) when cross_city_move = false and normally_remote = false (multi-select-ol10-r08, multi-select-ol10-r10)

## Execution Checklist
1. Verify mandatory sections a and b are included:
   - Section a: position (Office Coordinator), start_date (2027-01-25)
   - Section b: contact_name (Robin Hale), contact_email (robin.hale@example.org)
2. Include section d (handover method/date) because company_equipment = true:
   - handover_method (courier delivery), handover_date (2027-01-22)
3. Exclude sections c (training), e (relocation), f (access slot) based on flag states:
   - cohort_training = false → exclude section c
   - cross_city_move = false → exclude section e
   - normally_remote = false → exclude section f
4. Confirm no duplicate sections in draft
5. Call submit() when all required sections are correctly included

## Cautions
- Strictly follow flag-based inclusion rules - do not assume sections based on partial data
- Verify field values are copied verbatim from work_order.reference
- Duplicates disqualify the letter regardless of field correctness
- Only include sections explicitly triggered by flag states or reference data fields

Current observations and environment feedback always override this skill.