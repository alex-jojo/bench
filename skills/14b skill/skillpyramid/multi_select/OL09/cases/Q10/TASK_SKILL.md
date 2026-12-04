# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections are required in an onboarding letter based on employee attributes (cohort training, cross-city move, support requested) and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they appear to be universally required.
2. Include section c (training details) when `cohort_training` is true.
3. Include section e (relocation details) when `cross_city_move` is true.
4. Include section d (handover details) only when `company_equipment` is true.
5. Include section f (access slot) only when `normally_remote` is true.

## Retrieved Lessons
- Cross-city move (true) requires section e (relocation contact/deadline) [multi-select-ol09-r01]
- Cohort training (true) requires section c (training session/date) [multi-select-ol09-r08]
- Access slot (section f) is conditionally required based on `normally_remote` status [multi-select-ol09-r15]
- Sections a and b are always required regardless of attributes [multi-select-ol09-r19]

## Execution Checklist
1. Parse work_order.flags for attribute values
2. Verify reference data contains required field values
3. Write sections in this order: a, b, c, e
4. Confirm fields match work_order.reference exactly:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section e: relocation_contact, relocation_deadline
5. Do not include sections d or f in this case (company_equipment: false, normally_remote: false)
6. Submit when all required sections are correctly included

## Cautions
- Never include sections not explicitly required by policy
- Always copy field values directly from work_order.reference
- Avoid duplicate sections
- Verify attribute conditions before including conditional sections
- Section d (handover details) requires company_equipment: true
- Section f (access slot) requires normally_remote: true

Current observations and environment feedback always override this skill.