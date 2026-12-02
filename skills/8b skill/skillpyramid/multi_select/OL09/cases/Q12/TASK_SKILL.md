# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, using reference data for field values and following policy rules for section inclusion.

## Possible Strategies
1. Reuse foundational sections a and b for position/start date and contact info
2. Add conditional sections based on attribute combinations:
   - Section C (Training) if cohort_training is true
   - Section D (Relocation Support) if cross_city_move and support_requested are true
   - Section E (Equipment) if company_equipment is true
   - Section F (Access Slot) if normally_remote is true
   - Section G (Handover) if cross_city_move is true and handover details exist

## Retrieved Lessons
- Use always-required-sections-a-b for mandatory sections
- Conditional sections depend on up to two attributes
- Field values must match reference data exactly
- No duplicate sections allowed in the draft

## Execution Checklist
1. Reuse sections a and b from always-required-sections-a-b with:
   - Position: work_order.reference.position
   - Start Date: work_order.reference.start_date
   - Contact Name: work_order.reference.contact_name
   - Contact Email: work_order.reference.contact_email

2. If cohort_training is true:
   - Write section "C" with:
     - Training Session: work_order.reference.training_session
     - Training Date: work_order.reference.training_date

3. If cross_city_move and support_requested are both true:
   - Write section "D" with:
     - Relocation Contact: work_order.reference.relocation_contact
     - Relocation Deadline: work_order.reference.relocation_deadline
     - Support Requested: work_order.reference.support_requested

4. If company_equipment is true:
   - Write section "E" with:
     - Benefit Name: work_order.reference.benefit_name

5. If normally_remote is true:
   - Write section "F" with:
     - Access Slot: work_order.reference.access_slot

6. If cross_city_move is true and handover details exist:
   - Write section "G" with:
     - Handover Method: work_order.reference.handover_method
     - Handover Date: work_order.reference.handover_date

7. Submit the draft after all required sections are written with correct fields

## Cautions
- Ensure sections a and b are included exactly once through reuse
- Validate conditional sections only appear when their attribute conditions are met
- Check for duplicate sections before submission
- Field values must match reference data exactly for task success
- Submission must occur after all required sections are correctly written

Current observations and environment feedback always override this skill.