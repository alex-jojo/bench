# Onboarding Letter Conditional Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Document Composition: Prepare an onboarding letter with sections included based on employee attributes and reference data.

## Possible Strategies
1. Always include sections a (Position & Start Date) and b (Contact Information) via core employee details reuse
2. Include section c (Training) if `cohort_training` is true
3. Include section f (Access Slot) if `normally_remote` is true
4. Validate all sections against policy constraints
5. Submit the completed draft with exactly one copy of every required section

## Retrieved Lessons
- Sections a and b are always required (from multi-select-ol06-r08 and multi-select-ol06-r09)
- Section c (Training) is required when `cohort_training` is true (from multi-select-ol06-r09)
- Section f (Access Slot) is required when `normally_remote` is true (from multi-select-ol06-r09)
- Must not include sections without proper attribute triggers (from multi-select-ol06-r07)

## Execution Checklist
1. [reuse skill: core-employee-details | when: letter preparation | provides: position, start_date, contact_name, contact_email]
2. If `cohort_training` is true: 
   - write_section("c", { "training_session": "TR-4803", "training_date": "2027-02-09" })
3. If `normally_remote` is true: 
   - write_section("f", { "access_slot": "2027-02-08 11:00 UTC" })
4. Always include:
   - write_section("a", { "position": "Design Assistant", "start_date": "2027-02-08" })
   - write_section("b", { "contact_name": "Casey Moss", "contact_email": "casey.moss@example.org" })
5. Verify draft contains exactly one copy of each required section with correct fields
6. submit()

## Cautions
- Assumes attribute-policy mappings are correctly defined
- Requires accurate reference data
- May fail if section field values are mismatched
- Cannot include sections without proper attribute triggers
- Current observations and environment feedback always override this skill

## Reuse Plan
[reuse skill: core-employee-details | when: the workflow needs core-employee-details | provides: Provides mandatory position, start date, and contact information for all onboarding letters]