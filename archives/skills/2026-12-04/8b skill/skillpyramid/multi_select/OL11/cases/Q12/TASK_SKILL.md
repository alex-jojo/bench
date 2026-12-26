# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare and submit an onboarding letter by selecting required sections based on employee attributes and populating them with reference data fields.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Select required sections based on policy triggers
3. Populate sections with corresponding reference data fields
4. Validate all sections before submission

## Retrieved Lessons
- **Always Required Sections:** Sections 'a' (Position/Start Date) and 'b' (Contact Info) are mandatory for all employees.
- **Conditional Sections:** 
  - Section 'c' (Training Details) is required if `cohort_training` is true.
  - Section 'd' (Handover Details) is required if `support_requested` is true.
  - Section 'e' (Relocation Details) is required if both `cross_city_move` and `support_requested` are true.
  - Section 'f' (Access Slot) is required if `normally_remote` is true.
- **Field Mapping:** Reference data fields must be correctly mapped to section fields (e.g., `position` → section 'a', `training_session` → section 'c').

## Execution Checklist
1. **Attribute Analysis:** Confirm all flags are true: `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`
2. **Section Selection:** 
   - Include sections 'a', 'b', 'c', 'd', 'e', and 'f' based on attribute triggers
3. **Field Population:** 
   - Section 'a': position, start_date
   - Section 'b': contact_name, contact_email
   - Section 'c': training_session, training_date
   - Section 'd': handover_method, handover_date
   - Section 'e': relocation_contact, relocation_deadline
   - Section 'f': access_slot, benefit_name
4. **Validation:** Ensure no extra/duplicate sections and all fields match reference data
5. **Submission:** Call `submit()` after all sections are written

## Cautions
- Attribute combinations may trigger multiple section requirements
- Verify field values match reference data exactly
- No section order validation is required
- Ensure all required sections are included (no omissions)
- Watch for policy exceptions not covered in historical records

Current observations and environment feedback always override this skill.