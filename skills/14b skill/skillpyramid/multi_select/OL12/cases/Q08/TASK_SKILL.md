# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters based on policy rules and employee attributes

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section e (relocation contact/deadline) when support_requested is true
3. Verify field values directly from work_order.reference to ensure accuracy
4. Exclude sections not triggered by current attributes (e.g., equipment, training, access slots)

## Retrieved Lessons
- From multi-select-ol12-r05: Section e is required when support_requested is true, even if cross_city_move is false
- From multi-select-ol12-r11: Sections a and b are always required regardless of other flags
- From multi-select-ol12-r12: Fields must be copied verbatim from work_order.reference to avoid errors

## Execution Checklist
1. Parse work_order flags: 
   - support_requested = true
   - cross_city_move = false
   - company_equipment = false
   - cohort_training = false
   - normally_remote = false

2. Apply policy rules to determine required sections:
   - Always include: a (position/start date), b (contact info)
   - Conditionally include: e (relocation contact/deadline) due to support_requested = true

3. Write sections with correct fields:
   - Section a: position = "Design Assistant", start_date = "2027-03-01"
   - Section b: contact_name = "Casey Moss", contact_email = "casey.moss@example.org"
   - Section e: relocation_contact = "Jo Vale", relocation_deadline = "2027-03-08"

4. Submit when all required sections are correctly appended

## Cautions
- Must strictly follow policy rules for section inclusion (no assumptions about untested conditions)
- Fields must be copied directly from work_order.reference (e.g., use "2027-03-08" not modified dates)
- Duplicates or incorrect sections result in zero credit
- Submit only when all required sections are correctly appended (check for 3 sections: a, b, e)
- Never include sections not triggered by current attributes (e.g., equipment, training, access slots)

Current observations and environment feedback always override this skill.