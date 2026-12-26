# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a compliant onboarding letter by selecting required sections based on employee attributes and writing them with correct field values from reference data.

## Possible Strategies
1. Identify required sections using attribute-based conditions
2. Write sections with exact field values from reference data
3. Submit the letter with all required sections correctly implemented

## Retrieved Lessons
- Use conditional logic from onboarding-section-inclusion-rules to determine section requirements
- Reuse mandatory sections from position-start-date-contact-details for consistency
- Include Section D (Handover Method & Date) when company_equipment is true
- Ensure no duplicate sections are added
- Validate field values align with reference data exactly

## Execution Checklist
1. Verify employee attributes: 
   - company_equipment: true
   - cohort_training: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Write mandatory sections:
   - Section "a" (Position & Start Date) with:
     - position: Office Coordinator
     - start_date: 2027-01-25

   - Section "b" (Contact Details) with:
     - contact_name: Robin Hale
     - contact_email: robin.hale@example.org

3. Write conditional sections:
   - Section "d" (Handover Method & Date) with:
     - handover_method: courier delivery
     - handover_date: 2027-01-22

4. Submit the completed draft when all required sections are correctly implemented

## Cautions
- Incorrect section inclusion or field values will cause failure
- Must verify all sections against policy rules
- Do not add sections not required by attribute conditions
- Fields must match reference data exactly
- Reserve one call to submit the final letter

Current observations and environment feedback always override this skill.