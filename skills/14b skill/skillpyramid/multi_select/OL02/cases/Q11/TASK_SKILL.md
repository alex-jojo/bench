# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in the onboarding letter based on work order flags and ensure field values match reference data exactly.

## Possible Strategies
Evaluate each catalog section against work order flags (company_equipment, cross_city_move, normally_remote) and reference data to determine inclusion. Use policy rules that link attributes to specific sections.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides conditional logic for section inclusion based on flags. Always include sections a (position/start date) and b (contact details). Include section d (handover method/date) if company_equipment is true. Include section f (access slot) if normally_remote is true.
- **multi-select-ol02-r02**: Indicates cross_city_move may trigger relocation sections if support_requested is true.
- **multi-select-ol02-r04**: Confirms company_equipment triggers handover sections (d) and normally_remote triggers access slot (f).
- **multi-select-ol02-r07**: Confirms cross_city_move triggers handover sections (d) when company_equipment is true.

## Execution Checklist
1. **Always Include**:
   - Section **a** (position, start_date) from reference data.
   - Section **b** (contact_name, contact_email) from reference data.

2. **Conditionally Include**:
   - **Section d** (handover_method, handover_date) if `company_equipment` is true.
   - **Section f** (access_slot) if `normally_remote` is true.

3. **Exclude**:
   - **Section e** (relocation_contact, relocation_deadline) since `support_requested` is false.
   - **Section c** (training_session, training_date) since `cohort_training` is false.

4. **Validation**:
   - Ensure all field values are copied exactly from the reference data.
   - Avoid duplicate sections (only the first valid instance is rewarded).

5. **Completion**:
   - Call `submit()` when all required sections (a, b, d, f) are included with correct fields.

## Cautions
- Must strictly follow policy rules to avoid incorrect section inclusion.
- Field values must exactly match reference data (e.g., dates, names).
- No duplicate sections allowed.
- Submit only when all required sections are correctly included.

Current observations and environment feedback always override this skill.