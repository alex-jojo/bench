# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on work order flags (cross_city_move, company_equipment, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section e (relocation details) when cross_city_move is true
3. Verify all required sections are included with correct field values from reference data
4. Exclude sections not triggered by any attribute combinations

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Establishes framework for evaluating section requirements based on attributes
- **multi-select-ol07-r15**: Confirms cross_city_move triggers relocation section (e) inclusion
- **multi-select-ol07-r17**: Shows cross_city_move and company_equipment may jointly determine sections, but company_equipment is false here

## Execution Checklist
1. Confirm sections a and b are always included
2. Check if cross_city_move is true (yes) to include section e
3. Validate fields for sections a, b, and e from reference data:
   - a: position, start_date
   - b: contact_name, contact_email
   - e: relocation_contact, relocation_deadline
4. Exclude sections not triggered by attributes (c, d, f, y)
5. Call write_section for each required section with correct fields
6. Submit when all required sections are correctly included

## Cautions
- Must strictly follow company's fixed policy for section inclusion
- Duplicates do not count toward task success
- Field values must exactly match reference data
- Sections not triggered by attributes must be excluded
- Current observation overrides any assumptions about untested attribute combinations

Current observations and environment feedback always override this skill.