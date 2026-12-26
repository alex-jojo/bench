# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for an onboarding letter based on employee attributes and company policy, focusing on equipment-related provisions.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they are universally required.
2. Include section d (handover method/date) when `company_equipment` is true.
3. Exclude sections c (training), e (relocation), and x (referral code) when their triggering attributes (`cohort_training`, `cross_city_move`, `support_requested`) are false.
4. Verify field values directly from the work order reference data.

## Retrieved Lessons
- From **multi-select-ol09-r14**: Sections a and b are always required, and section d is conditionally required based on `company_equipment`.
- From **multi-select-ol09-r02**: Section x (referral code) is excluded when `support_requested` and `cross_city_move` are both false.
- From **multi-select-ol09-r10**: Section d aligns with `company_equipment: true` in the current profile.

## Execution Checklist
1. Write section **a** with fields: 
   - position: `Office Coordinator`
   - start_date: `2027-01-25`
2. Write section **b** with fields:
   - contact_name: `Robin Hale`
   - contact_email: `robin.hale@example.org`
3. Write section **d** with fields:
   - handover_method: `courier delivery`
   - handover_date: `2027-01-22`
4. Submit the draft when all required sections are correctly included.

## Cautions
- Avoid adding sections c, e, or x as their triggering attributes are false.
- Ensure no duplicate sections are written.
- Verify that all field values are copied directly from the work order reference.

Current observations and environment feedback always override this skill.