# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from reference data
3. Write sections using the write_section tool
4. Submit the final letter

## Retrieved Lessons
- Use attribute-based rules to determine section inclusion
- Always include mandatory sections "a" and "b" for position/start date and contact details
- Include Section "f" (Access Slot) when normally_remote is true
- Ensure fields match reference data exactly
- Avoid duplicate sections

## Execution Checklist
1. Check employee attributes: normally_remote is true, others are false
2. Write Section "a" (Position/Start Date) with:
   - position: "Design Assistant"
   - start_date: "2027-02-15"
3. Write Section "b" (Contact Details) with:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"
4. Write Section "f" (Access Slot) with:
   - access_slot: "2027-02-15 09:30 UTC"
   - benefit_name: "museum pass"
5. Submit the draft when all required sections are correctly written

## Cautions
- No other sections are required due to false attributes
- Ensure exact field values match reference data
- Avoid adding duplicate sections
- Submit only after verifying all sections are correct

Current observations and environment feedback always override this skill.