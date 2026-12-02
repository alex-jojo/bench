# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by determining required sections based on employee attributes, writing sections with correct field values from reference data, and submitting when complete.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Write required sections with exact field values from reference data
3. Submit when all required sections are correctly written

## Retrieved Lessons
- Always include sections 'a' (Position/Start Date) and 'b' (Contact Information) regardless of attributes
- Include additional sections based on attribute combinations (up to two attributes per section)
- Validate fields match reference data when included
- Ensure exactly one copy of each required section

## Execution Checklist
1. Check current observation for attribute values:
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false
   - cohort_training: false

2. Write required sections:
   - Section 'a' (Position & Start Date):
     - Fields: position="Office Coordinator", start_date="2027-01-25"
   - Section 'b' (Contact Information):
     - Fields: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section 'd' (Equipment Provision):
     - Fields: company_equipment="true", access_slot="2027-01-25 09:30 UTC"
   - Section 'e' (Benefits):
     - Fields: benefit_name="book voucher", referral_code="REF-2686"

3. Verify no duplicate sections exist
4. Submit the draft when all required sections are written with correct fields

## Cautions
- Field values must exactly match reference data
- Duplicate sections invalidate the entire letter
- Submit only after verifying all required sections
- Attribute combinations may affect section requirements

Current observations and environment feedback always override this skill.