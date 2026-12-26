# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes, using reference data to populate fields.

## Possible Strategies
1. Reuse mandatory sections for all employees (Position/Start Date, Contact Information)
2. Include conditional sections based on attribute values:
   - Section C (Training Session/Date) if cohort_training is true
   - Section E (Relocation Support) if support_requested is true
   - Section D (Handover Details) if cross_city_move is true and support_requested is true
   - Section F (Access Slot) if normally_remote is true
   - Section G (Benefit Name) if company_equipment is true

## Retrieved Lessons
- Mandatory sections (A/B) must always be included via the always-required-sections skill
- Conditional sections follow attribute-based logic from multi-select-ol12-r16
- Field values must match reference data exactly as provided in the work_order.reference object
- No duplicate sections allowed - verify section inclusion against policy constraints

## Execution Checklist
1. Confirm mandatory sections are included via reuse:
   - Section A (Position & Start Date) with values: "Office Coordinator", "2027-01-18"
   - Section B (Contact Information) with values: "Casey Moss", "casey.moss@example.org"

2. Check conditional sections based on attribute values:
   - Since cohort_training is true, include Section C with fields:
     - "training_session": "TR-9687"
     - "training_date": "2027-01-20"

3. Verify no other sections apply:
   - cross_city_move is false → Section D not needed
   - support_requested is false → Section E not needed
   - normally_remote is false → Section F not needed
   - company_equipment is false → Section G not needed

4. Execute write_section calls in any order for required sections
5. Submit the finalized letter after validating all sections

## Cautions
- Do not include sections not triggered by attribute combinations
- Verify field values match reference data exactly
- Prevent duplicate section entries
- Reserve final submit call until all sections are validated
- If any section fails validation, the entire letter is considered incomplete

Current observations and environment feedback always override this skill.