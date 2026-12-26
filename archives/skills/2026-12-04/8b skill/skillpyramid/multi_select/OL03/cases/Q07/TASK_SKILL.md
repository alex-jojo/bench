# Onboarding Letter with Conditional Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter containing mandatory foundational sections and conditional relocation details when a cross-city move is required.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Conditionally include relocation sections based on cross_city_move attribute
3. Write sections with field values from reference data
4. Submit the completed letter when all required sections are correctly written

## Retrieved Lessons
- Use position-start-date-contact-info skill for mandatory sections A and B
- Include relocation contact (Section C) and deadline (Section D) when cross_city_move is true
- Write handover details (Section E) when normally_remote is true
- Add company equipment section (Section F) when company_equipment is true

## Execution Checklist
1. Verify cross_city_move flag is true in work_order.flags
2. Write Section A (Position & Start Date) using reused skill
3. Write Section B (Contact Info) using reused skill
4. If cross_city_move is true:
   - Write Section C (Relocation Contact) with relocation_contact value
   - Write Section D (Relocation Deadline) with relocation_deadline value
5. Check for duplicate sections in draft
6. Call submit() when all required sections are present with correct fields

## Cautions
- Assumes reference data contains necessary field values
- Requires exactly one copy of each required section
- No section may appear more than once in the final draft
- Current observation shows cross_city_move: true, support_requested: false, normally_remote: false

Current observations and environment feedback always override this skill.