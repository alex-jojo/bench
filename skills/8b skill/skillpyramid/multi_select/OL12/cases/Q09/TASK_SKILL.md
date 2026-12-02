# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes, using the write_section tool to populate fields from the work order reference data.

## Possible Strategies
1. Identify required sections based on cross_city_move and support_requested flags
2. Extract field values from work order reference data
3. Execute write_section calls for each required section
4. Submit the completed draft when all required sections are included

## Retrieved Lessons
- Use always-required-sections for foundational sections (Position/Start Date, Contact Information)
- Include Section D (Handover Details) when cross_city_move is true
- Include Section E (Relocation Support) when support_requested is true
- Verify all fields match reference data exactly
- Prevent duplicate sections through strict attribute-based inclusion rules

## Execution Checklist
1. Call write_section for Section A (Position & Start Date) with:
   - position: "Project Analyst"
   - start_date: "2027-03-08"

2. Call write_section for Section B (Contact Information) with:
   - contact_name: "Alex Reed"
   - contact_email: "alex.reed@example.org"

3. Call write_section for Section D (Handover Details) with:
   - handover_method: "desk pickup"
   - handover_date: "2027-03-05"

4. Call write_section for Section E (Relocation Support) with:
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-03-15"

5. Call submit() to finalize the letter

## Cautions
- Ensure no duplicate sections are included
- Verify all field values match the reference data exactly
- Reserve one call for submit() after all sections are written
- Do not include sections not explicitly required by attribute rules

Current observations and environment feedback always override this skill.