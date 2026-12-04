# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in the onboarding letter based on work order flags and ensure field values match reference data exactly.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details).
2. Include section c (training session/date) if `cohort_training` is true.
3. Include section d (handover method/date) if `company_equipment` is true.
4. Exclude sections e (relocation) and f (access slot) when `cross_city_move` is false and `normally_remote` is false, respectively.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides method for conditional inclusion based on work order flags and reference data.
- **multi-select-ol02-r16**: Confirms sections a, b, c, and d are included when `cohort_training: true` and `company_equipment: true`.
- **multi-select-ol02-r20**: Highlights the importance of field accuracy from reference data to avoid submission failures.

## Execution Checklist
1. **Validate flags**: Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote` from the work order.
2. **Include required sections**:
   - Always write sections a and b with fields from `reference.position`, `reference.start_date`, `reference.contact_name`, and `reference.contact_email`.
   - If `cohort_training: true`, write section c with `reference.training_session` and `reference.training_date`.
   - If `company_equipment: true`, write section d with `reference.handover_method` and `reference.handover_date`.
3. **Exclude unnecessary sections**: Do not include section e (relocation) when `cross_city_move: false` or `support_requested: false`. Do not include section f (access slot) when `normally_remote: false`.
4. **Verify field values**: Ensure all fields are copied **exactly** from the reference data (e.g., `training_date: "2027-02-04"`).
5. **Submit**: Call `submit()` only when all required sections are correctly added with valid fields.

## Cautions
- Incorrect field values (e.g., wrong dates) invalidate the entire letter.
- Duplicate sections (even if correct) result in task failure.
- Always verify that `cross_city_move` and `support_requested` are both true before including section e.
- Ensure `normally_remote: true` before including section f, even if `access_slot` exists in the reference data.

Current observations and environment feedback always override this skill.