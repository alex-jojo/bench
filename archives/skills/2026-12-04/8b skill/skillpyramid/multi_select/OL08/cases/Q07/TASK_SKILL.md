# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates onboarding letters by evaluating employee attributes to determine required sections, extracting relevant fields from reference data, and submitting the completed letter.

## Possible Strategies
1. Reuse always-required sections (a and b) for all employees
2. Conditionally add sections based on attribute values
3. Verify field values match reference data
4. Submit the completed letter with exactly one copy of each required section

## Retrieved Lessons
- Use always-required-sections for foundational content (position, start date, contact info)
- Include section D (Move Details) when cross_city_move is true
- Avoid adding sections unless their trigger conditions are met
- Ensure field values exactly match reference data
- Prevent duplicate sections in the draft

## Execution Checklist
1. **Verify attributes**: Confirm cross_city_move is true (current observation)
2. **Write section a** (Position & Start Date) with:
   - position: "Project Analyst"
   - start_date: "2027-02-22"
3. **Write section b** (Contact Details) with:
   - contact_name: "Robin Hale"
   - contact_email: "robin.hale@example.org"
4. **Write section d** (Move Details) with:
   - handover_method: "desk pickup"
   - handover_date: "2027-02-19"
5. **Submit** the completed letter

## Cautions
- Do not include sections for attributes that are false (e.g., support_requested, company_equipment)
- Ensure no duplicate sections are written
- Field values must match reference data exactly
- Reserve one call for submission
- Current observations override all pre-defined rules

Current observations and environment feedback always override this skill.