# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional inclusion of onboarding letter sections based on work order flags and reference data validation.

## Possible Strategies
Evaluate each catalog section against the work order's flags (cross_city_move, support_requested, etc.) and reference data to determine inclusion. Write sections with exact field values from the work order. Submit only when all required sections are correctly included.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Conditional inclusion logic based on work order flags. Sections a (position/start date) and b (contact info) are always required. Section e (relocation details) requires both cross_city_move and support_requested to be true. Other sections depend on specific flag combinations.
- **multi-select-ol02-r01**: Confirms sections a, b, and f are included when normally_remote and cross_city_move are true. Section y (benefit) is excluded when support_requested is false.
- **multi-select-ol02-r07**: Validates that section d (handover method/date) is included when cross_city_move is true, but only if company_equipment is also true.

## Execution Checklist
1. **Always Include**:
   - Section **a** (position, start_date) from reference data.
   - Section **b** (contact_name, contact_email) from reference data.

2. **Conditionally Include**:
   - **Section e** (relocation_contact, relocation_deadline) only if both `cross_city_move` and `support_requested` are true.
   - **Section d** (handover_method, handover_date) only if `company_equipment` is true.
   - **Section f** (access_slot) only if `normally_remote` is true.

3. **Validation**:
   - Ensure all field values are copied **exactly** from the reference data.
   - Avoid duplicate sections (only the first valid instance is rewarded).
   - Confirm no required sections are omitted based on flag evaluations.

4. **Submission**:
   - Call `submit()` only when the draft contains exactly one copy of every required section with all fields correct.

## Cautions
- Must verify field values against work order reference data.
- Avoid duplicate sections, as they result in task failure.
- Ensure no required sections are omitted based on flag evaluations (e.g., section e requires both cross_city_move and support_requested).
- Incorrect field values (e.g., wrong dates) invalidate the entire letter.

Current observations and environment feedback always override this skill.