# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and work order data, ensuring correct field values and proper section inclusion.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from work order reference data
3. Write each required section with correct field values
4. Submit the completed letter when all required sections are included

## Retrieved Lessons
- **Section "a" (Position & Start Date):** Always required (mandatory)
- **Section "b" (Contact Info):** Always required (mandatory)
- **Section "e" (Relocation Contact & Deadline):** Required when both `cross_city_move` and `support_requested` are true
- **Section "f" (Access Slot):** Required when `cross_city_move` is true (per multi-select-ol05-r09)
- **Section "c" (Training):** Required only if `cohort_training` is true
- **Section "d" (Handover):** Required if `company_equipment` is true
- **Section "x" (Referral Code):** Not required when both `cross_city_move` and `support_requested` are true

## Execution Checklist
1. **Verify flags:** Confirm `cross_city_move` = true and `support_requested` = true
2. **Mandatory sections:** 
   - Write section "a" with position "Project Analyst" and start date "2027-03-08"
   - Write section "b" with contact name "Alex Reed" and email "alex.reed@example.org"
3. **Conditional sections:** 
   - Write section "e" with relocation contact "Jo Vale" and deadline "2027-03-15"
   - Write section "f" with access slot "2027-03-08 11:00 UTC"
4. **Exclude unneeded sections:** 
   - Skip section "c" (cohort_training = false)
   - Skip section "d" (company_equipment = false)
   - Skip section "x" (referral_code not required for this profile)
5. **Final submission:** Call submit() after all required sections are written with correct fields

## Cautions
- Ensure no duplicate sections are added
- Verify all field values match the work order reference data exactly
- Avoid including sections not required by the current attribute combination
- If any section fails validation, do not add a duplicate copy

Current observations and environment feedback always override this skill.