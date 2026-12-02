# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, and populate them with the correct information from the reference data.

## Possible Strategies
1. Evaluate each catalog section against the five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. Map reference data to section fields when required.
3. Ensure correct section inclusion and field values based on the policy.

## Retrieved Lessons
- **cross_city_move = true** → Include sections d (handover) and e (relocation).
- **normally_remote = true** → Include section a (position/start date).
- **contact_name** and **contact_email** (Section b) are always required.
- **access_slot** (Section f) is included when normally_remote is true.
- **referral_code** (Section x) is included when present in the reference data.
- **support_requested = false** → Exclude section c (training).

## Execution Checklist
- **Section a**: Include if normally_remote is true. Fields: position, start_date.
- **Section b**: Always include. Fields: contact_name, contact_email.
- **Section d**: Include if cross_city_move is true. Fields: handover_method, handover_date.
- **Section e**: Include if cross_city_move is true. Fields: relocation_contact, relocation_deadline.
- **Section f**: Include if normally_remote is true. Fields: access_slot.
- **Section x**: Include if referral_code is present. Fields: referral_code.

## Cautions
- Only include sections when their attributes are true.
- Verify field values match the reference data.
- Avoid adding sections not required by the policy.
- Ensure no extra or duplicate sections are included.
- Submit only after all required sections are correctly included with valid fields.