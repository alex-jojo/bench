# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in an onboarding letter based on employee attributes and reference data.

## Possible Strategies
1. Identify always-required sections (a, b) and conditional sections based on attributes.
2. Include relocation sections (e) when support_requested is true.
3. Verify section inclusion against policy rules and reference data.

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section e (relocation_contact, relocation_deadline) when support_requested is true
- Exclude sections not explicitly required by attributes or policy

## Execution Checklist
1. **Always Required Sections**:
   - Write section a with position: "Design Assistant", start_date: "2027-03-01"
   - Write section b with contact_name: "Casey Moss", contact_email: "casey.moss@example.org"

2. **Conditional Sections**:
   - Since support_requested is true, write section e with relocation_contact: "Jo Vale", relocation_deadline: "2027-03-08"

3. **Policy Verification**:
   - Ensure no section is included more than once
   - Confirm all fields match reference data
   - Verify relocation sections (e) are only included when support_requested is true

## Cautions
- Do not include sections not explicitly required by attributes or policy
- Always verify field values against reference data
- If a section is incorrectly included, subsequent attempts will fail
- Submit only when all required sections are correctly included

Current observations and environment feedback always override this skill.