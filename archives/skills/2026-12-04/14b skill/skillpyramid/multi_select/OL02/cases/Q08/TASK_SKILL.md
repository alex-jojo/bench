# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional inclusion of onboarding letter sections based on work order flags and reference data validation.

## Possible Strategies
Evaluate each catalog section against the work order's flags and reference data using the company's fixed policy. Include sections where conditions are met, then write them with correct field values.

## Retrieved Lessons
- onboarding-letter-section-inclusion-policy: Conditional inclusion logic based on flags and reference data validation
- multi-select-ol02-r01: Section y (benefit) is excluded when support_requested is false, suggesting it may be required when true
- multi-select-ol02-r02: Sections a, b, and d are required when cohort_training, company_equipment, and cross_city_move are true
- multi-select-ol02-r04: Sections a, b, c, d, and f are included based on flag combinations
- multi-select-ol02-r06: Sections a, b, and f are required when their fields are present in reference data
- multi-select-ol02-r07: Sections a and b are always required; section d is required when cross_city_move is true

## Execution Checklist
1. **Always Include**:
   - Section a (position, start_date)
   - Section b (contact_name, contact_email)

2. **Conditionally Include**:
   - Section c (training_session, training_date) if `cohort_training` is true
   - Section d (handover_method, handover_date) if `company_equipment` is true
   - Section e (relocation_contact, relocation_deadline) if both `cross_city_move` and `support_requested` are true
   - Section f (access_slot) if `normally_remote` is true

3. **Validation**:
   - Ensure all field values are copied **exactly** from the reference data
   - Avoid duplicate sections (only the first valid instance is rewarded)

4. **Current Context**:
   - `support_requested` is true, but `cross_city_move` is false → Section e is not required
   - `cohort_training`, `company_equipment`, and `normally_remote` are false → Sections c, d, and f are not required

## Cautions
- Must ensure field values are copied directly from work_order.reference, not assumed
- Duplicate sections or incorrect field values result in zero credit
- Section e requires both `cross_city_move` and `support_requested` to be true
- The benefit section (if present) may be conditionally required based on `support_requested` but is not explicitly defined in the main policy

Current observations and environment feedback always override this skill.