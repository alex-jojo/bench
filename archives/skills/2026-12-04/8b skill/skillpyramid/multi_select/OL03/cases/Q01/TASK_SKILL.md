# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with required sections based on employee attributes, using reference data to populate fields and submitting the completed letter.

## Possible Strategies
1. Analyze employee flags to determine section inclusion rules
2. Write required sections with correct field values from reference data
3. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- Always include sections A (Position/Start Date) and B (Contact Info) as foundational elements
- Conditional sections (C, D, E, F, G) depend on specific flags being true
- No section may appear more than once in the final draft
- Use exact section IDs from the catalog

## Execution Checklist
1. Verify all flags are false (no active flags present)
2. Write Section A (Position/Start Date) with:
   - position: "Project Analyst"
   - start_date: "2027-01-11"
3. Write Section B (Contact Info) with:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"
4. Confirm draft contains exactly two sections with correct fields
5. Call submit() to finalize the letter

## Cautions
- Assumes all flags are false when no active flags are present
- Requires accurate mapping of reference data to section fields
- No conditional sections should be included when all flags are false
- Ensure sections A and B are included even when no flags are active

Current observations and environment feedback always override this skill.