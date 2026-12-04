# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on work order flags and reference data fields

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include sections based on flag states:
   - Section e (relocation details) when cross_city_move = true
   - Section c (training details) when cohort_training = true
   - Section d (handover method/date) when company_equipment = true
   - Section f (access slot) when normally_remote = true
3. Exclude sections not triggered by flag states or reference data

## Retrieved Lessons
- Always include sections a and b regardless of flags (conditional-onboarding-section-inclusion)
- Section e is included when cross_city_move = true (multi-select-ol10-r01)
- Section e may require both cross_city_move and support_requested = true (multi-select-ol10-r08)
- Section f is included when normally_remote = true (multi-select-ol10-r04)

## Execution Checklist
1. Parse work order flags:
   - cross_city_move: true
   - support_requested: false
   - normally_remote: false
   - company_equipment: false
   - cohort_training: false

2. Evaluate section requirements:
   - Section a: Always required
   - Section b: Always required
   - Section e: Required due to cross_city_move = true
   - Section f: Not required (normally_remote = false)
   - Section c: Not required (cohort_training = false)
   - Section d: Not required (company_equipment = false)

3. Write required sections with correct fields:
   - Section a: position="Project Analyst", start_date="2027-02-22"
   - Section b: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section e: relocation_contact="Chris Lane", relocation_deadline="2027-03-01"

4. Verify no duplicate sections are included

## Cautions
- Section e inclusion may depend on both cross_city_move and support_requested flags
- Must verify field values against reference data
- Avoid including sections not explicitly triggered by flag states
- Duplicates disqualify the letter regardless of field correctness

Current observations and environment feedback always override this skill.