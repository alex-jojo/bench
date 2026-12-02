# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes, using reference data to populate fields and submit the completed letter.

## Possible Strategies
1. Reuse mandatory sections for position/start date and contact details
2. Conditionally add sections based on attribute values (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
3. Use write_section tool to append sections with correct field values
4. Submit the completed letter when all required sections are included

## Retrieved Lessons
- **onboarding-section-inclusion-rules**: 
  - Include Section "f" (Access Slot) if normally_remote is true
  - Include Section "d" (Handover Method & Date) if company_equipment is true
  - Include Section "c" (Training Session & Date) if cohort_training is true
  - Include Section "e" (Relocation Support) if cross_city_move or support_requested is true
  - Include Section "x" (Referral Code) if support_requested is true
- **onboarding-mandatory-sections**: 
  - Always include Section "a" (Position & Start Date) with position and start_date
  - Always include Section "b" (Contact Details) with contact_name and contact_email

## Execution Checklist
1. **Verify mandatory sections**: 
   - Write Section "a" with position: "Project Analyst", start_date: "2027-01-11"
   - Write Section "b" with contact_name: "Sam Dale", contact_email: "sam.dale@example.org"
2. **Check conditional attributes**: 
   - All flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are false
   - No conditional sections required
3. **Final validation**: 
   - Confirm draft contains exactly sections "a" and "b" with correct fields
   - Ensure no duplicate sections
   - Verify field values match reference data exactly
4. **Submit**: 
   - Call submit() when all required sections are correctly included

## Cautions
- Assume all flags are false when no active flags are present
- Verify section field values match reference data exactly
- Avoid including conditional sections when attributes are false
- Do not modify mandatory sections logic - they must always be included
- Fields must match reference data exactly (e.g., "2027-01-11" not "2027-01-11 UTC")

Current observations and environment feedback always override this skill.