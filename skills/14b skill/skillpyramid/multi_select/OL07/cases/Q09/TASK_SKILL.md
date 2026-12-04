# Onboarding Letter Section Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement the company's document-generation policy for onboarding letters by selecting required sections based on work order attributes and populating them with reference data.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Evaluate conditional sections based on attributes:
   - Section e (relocation details) when cross_city_move OR support_requested is true
   - Section c (training details) when cohort_training is true
   - Section d (handover method/date) when company_equipment is true
   - Section f (access slot) when normally_remote is true
3. Verify all required sections are included with correct field values from reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- The core inclusion policy requires sections a and b unconditionally (from onboarding-letter-section-inclusion-policy)
- Section e is required when cross_city_move is true (from multi-select-ol07-r15)
- Section e is also required when support_requested is true (from multi-select-ol07-r09)
- Sections not triggered by attributes must be excluded even if reference data exists (from multi-select-ol07-r01)

## Execution Checklist
1. Parse work order flags:
   - cross_city_move: true
   - support_requested: true
   - cohort_training: false
   - company_equipment: false
   - normally_remote: false

2. Write required sections:
   - Section a: position, start_date (always required)
   - Section b: contact_name, contact_email (always required)
   - Section e: relocation_contact, relocation_deadline (triggered by cross_city_move and support_requested)

3. Verify field values:
   - Use reference data values exactly as provided
   - Confirm position: "Project Analyst"
   - Confirm start_date: "2027-03-08"
   - Confirm contact_name: "Alex Reed"
   - Confirm contact_email: "alex.reed@example.org"
   - Confirm relocation_contact: "Jo Vale"
   - Confirm relocation_deadline: "2027-03-15"

4. Exclude unneeded sections:
   - Do not include section c (training details) as cohort_training is false
   - Do not include section d (handover method/date) as company_equipment is false
   - Do not include section f (access slot) as normally_remote is false

5. Submit when all required sections are correctly included

## Cautions
- Strictly follow the section inclusion policy to avoid incorrect section inclusion/omission
- Never include sections not triggered by the attribute conditions
- Ensure field values are directly copied from reference data without modification
- Avoid duplicate sections as they earn zero credit
- Confirm task success only when all required sections are present with correct values

Current observations and environment feedback always override this skill.