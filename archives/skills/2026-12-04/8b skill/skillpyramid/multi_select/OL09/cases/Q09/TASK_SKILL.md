# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes and reference data, ensuring correct field values and section inclusion rules.

## Possible Strategies
1. Reuse foundational sections a and b for position/start date and contact info
2. Include conditional sections based on attribute combinations
3. Verify field values match reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Use always-required-sections-a-b for mandatory sections
- Include section D (Relocation Support) when both cross_city_move and support_requested are true
- Avoid duplicate sections and ensure field value accuracy
- Follow exact attribute trigger conditions for conditional sections

## Execution Checklist
1. Write section "a" (Position & Start Date) with:
   - position: "Project Analyst"
   - start_date: "2027-03-08"

2. Write section "b" (Contact Information) with:
   - contact_name: "Alex Reed"
   - contact_email: "alex.reed@example.org"

3. Write section "d" (Relocation Support) with:
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-03-15"
   - support_requested: "true"

4. Submit the draft after verifying:
   - All sections are present exactly once
   - Field values match reference data
   - No duplicate sections

Current observations and environment feedback always override this skill.