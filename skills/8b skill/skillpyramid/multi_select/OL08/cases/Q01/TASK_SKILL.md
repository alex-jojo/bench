# Onboarding Letter Conditional Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including mandatory sections for all employees and conditionally adding task-specific sections based on employee attributes.

## Possible Strategies
1. Reuse always-required sections (a and b) for all employees
2. Add conditional sections (d, e, f) only when their corresponding flags are true
3. Verify field values match reference data exactly
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Info) through reuse
- Conditional sections d (Handover Details), e (Relocation Support), and f (Access Slot) are only added when their respective flags are true
- Field values must match reference data exactly
- No duplicate sections allowed

## Execution Checklist
1. [reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]
   - Write section "a" with position and start_date from reference data
   - Write section "b" with contact_name and contact_email from reference data
2. Check all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are false
3. Since all flags are false, no conditional sections (d, e, f) are required
4. Confirm draft contains exactly sections a and b with correct fields
5. Call submit() to finalize the letter

## Cautions
- All flags are false, so no conditional sections will be included
- Ensure sections a and b are included exactly once with correct fields
- Verify field values match reference data exactly
- Do not include sections not required by the policy
Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: always-required-sections | when: the workflow needs always-required-sections | provides: Provides foundational sections for all onboarding letters]