# Onboarding Letter Conditional Sections Composition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with mandatory foundational sections and conditional sections based on employee attributes, ensuring correct field values from reference data.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact info
2. Add conditional sections based on support_requested flag
3. Validate all sections against reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Use position-start-date-contact-info skill for mandatory sections A and B
- Add Section E (Relocation Support) when support_requested is true
- Ensure conditional sections only appear when their flags are true
- Validate field values against reference data in work_order

## Execution Checklist
1. Write Section A (Position/Start Date) using position: "Design Assistant", start_date: "2027-03-01" from reference
2. Write Section B (Contact Info) using contact_name: "Casey Moss", contact_email: "casey.moss@example.org" from reference
3. Since support_requested: true, write Section E (Relocation Support) with:
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-03-08"
4. Verify no duplicate sections exist
5. Call submit() once all required sections are correctly included

## Cautions
- Ensure all fields match exact values in reference data
- Do not add sections for false flags (company_equipment, cross_city_move, normally_remote)
- Validate section order doesn't contain duplicates
- Submit only after confirming all required sections are present with correct fields

Current observations and environment feedback always override this skill.