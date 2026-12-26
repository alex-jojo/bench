# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter with required sections based on employee attributes, focusing on cross-city move scenarios.

## Possible Strategies
1. Identify required sections using attribute-based conditional logic
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter when all sections are correctly included

## Retrieved Lessons
- Use attribute-based rules to determine section inclusion:
  - Include Section E (Relocation Support) when cross_city_move is true or support_requested is true
  - Include Section X (Referral Code) only when support_requested is true
  - Always include mandatory sections a and b through position-start-date-contact-details reuse
- Validate fields match reference data exactly
- Ensure no duplicate sections are added

## Execution Checklist
1. Confirm cross_city_move is true (current observation: true)
2. Include mandatory sections a and b via position-start-date-contact-details:
   - Section a: Position/Start Date
   - Section b: Contact Details
3. Add Section e (Relocation Support) due to cross_city_move:
   - Fields: relocation_contact, relocation_deadline
4. Verify no other sections apply (support_requested is false, so no Section x)
5. Call submit() when all required sections are correctly included

## Cautions
- This skill assumes correct implementation of section inclusion rules
- Incorrect section inclusion or field values will cause failure
- No commands available for execution - rely on tool calls and reference data

Current observations and environment feedback always override this skill.