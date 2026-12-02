# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by determining required sections based on employee attributes and writing them with correct fields from the reference data.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Write sections with exact field values from reference data
3. Submit the completed letter when all required sections are correctly written

## Retrieved Lessons
- Use conditional logic from onboarding-section-inclusion-rules to determine section inclusion
- Reuse mandatory sections for position/start date and contact details
- Include Section "c" (Training Session & Date) when cohort_training is true
- Ensure fields match reference data exactly
- Avoid duplicate sections

## Execution Checklist
1. Verify cohort_training is true (current profile indicates this)
2. Write mandatory sections "a" (Position & Start Date) and "b" (Contact Details) using reference data:
   - Position: Office Coordinator
   - Start Date: 2027-01-18
   - Contact Name: Casey Moss
   - Contact Email: casey.moss@example.org
3. Write Section "c" (Training Session & Date) with:
   - Training Session: TR-9687
   - Training Date: 2027-01-20
4. Confirm no other sections are required based on attribute values
5. Call submit() when all required sections are written correctly

## Cautions
- Do not include sections for company_equipment, cross_city_move, or support_requested as they are false
- Ensure no duplicate sections are added
- Verify all fields match reference data exactly
- Reserve submit() for the final step only

Current observations and environment feedback always override this skill.