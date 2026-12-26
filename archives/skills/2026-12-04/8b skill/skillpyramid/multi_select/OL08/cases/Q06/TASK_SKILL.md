# Onboarding Letter for Normally Remote Employee

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter for a normally remote employee by including required sections based on policy rules and submitting the completed document.

## Possible Strategies
1. Reuse foundational sections for all employees (sections a and b)
2. Add conditional sections based on normally_remote attribute
3. Verify all fields match reference data
4. Submit the completed letter with exactly one copy of every required section

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact details) through reuse
- Add section F (Remote Setup) when normally_remote is true
- Ensure field values match reference data exactly
- No duplicate sections allowed
- Conditional sections only appear when their attribute triggers are met

## Execution Checklist
1. Confirm normally_remote flag is true (current observation: true)
2. Write section "a" with position and start date from reference data
3. Write section "b" with contact name and email from reference data
4. Write section "f" with access_slot details from reference data
5. Verify all sections have correct fields:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section f: access_slot
6. Call submit() when all required sections are present with correct fields

## Cautions
- Assumes reference data fields are accurate
- Requires exact match of section IDs and field names
- No section may be written without proper attribute trigger
- Field values must match reference data exactly
- An extra or duplicate section earns zero credit

Current observations and environment feedback always override this skill.