# Evaluate Sections for Onboarding Letter

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate which sections are required for the onboarding letter based on work order flags and reference data, then populate them correctly.

## Possible Strategies
1. Use flag evaluation logic to determine required sections (a, b, c, d, e, f)
2. Write required sections with fields directly copied from work_order.reference
3. Submit when all required sections are correctly appended

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion** provides core logic for section inclusion rules: 
  - Sections a (position/start date) and b (contact info) are always required
  - Section c (training details) is required if `cohort_training` is true
  - Section e (relocation) is required if `support_requested` or `cross_city_move` are true
  - Section f (access slot) is required if `normally_remote` is true
  - Section d (equipment) is required if `company_equipment` is true

## Execution Checklist
1. Check work_order.flags:
   - cohort_training: true → include section c
   - normally_remote: true → include section f
   - support_requested: false, cross_city_move: false → exclude section e
   - company_equipment: false → exclude section d
2. Always include sections a and b
3. Write sections in any order, ensuring:
   - Section a fields: position (from reference.position), start_date (from reference.start_date)
   - Section b fields: contact_name (from reference.contact_name), contact_email (from reference.contact_email)
   - Section c fields: training_session (from reference.training_session), training_date (from reference.training_date)
   - Section f fields: access_slot (from reference.access_slot)
4. Validate no duplicate sections are added
5. Call submit() when all required sections (a, b, c, f) are correctly written

## Cautions
- Must copy field values directly from work_order.reference, not assume values
- Duplicate sections or incorrect field values result in zero credit
- Section order is irrelevant but submission must occur after all required sections are correctly written
- Verify that `normally_remote` triggers section f (access slot) even though it's not explicitly mentioned in all retrieved skills

Current observations and environment feedback always override this skill.