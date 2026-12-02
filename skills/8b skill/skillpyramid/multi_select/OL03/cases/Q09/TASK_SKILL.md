# Onboarding Letter with Conditional Sections (OL03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter containing mandatory foundational sections and conditional relocation details when cross-city moves and support requests are present.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact info
2. Include conditional sections for cross-city moves and relocation support
3. Validate section requirements against policy constraints
4. Submit completed letter with exactly one copy of each required section

## Retrieved Lessons
- Use position-start-date-contact-info for mandatory sections A and B
- Include Section D (Handover Details) when cross_city_move is true
- Include Section E (Relocation Support) when support_requested is true
- Ensure no duplicate sections in the final draft

## Execution Checklist
1. Write Section A (Position & Start Date) using position and start_date from reference
2. Write Section B (Contact Info) using contact_name and contact_email from reference
3. Write Section D (Handover Details) with handover_method and handover_date from reference
4. Write Section E (Relocation Support) with relocation_contact and relocation_deadline from reference
5. Verify all sections have correct field values from work_order.reference
6. Call submit() when all required sections are present

## Cautions
- Assumes section requirements are based on cross_city_move and support_requested flags
- May need adjustment for other attribute combinations
- Ensure no duplicate sections are added
- Verify all field values match the reference data exactly

Current observations and environment feedback always override this skill.