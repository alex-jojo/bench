# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cohort training, company equipment, etc.)

## Possible Strategies
Evaluate each catalog section against inclusion rules derived from historical episodes, prioritizing:
1. Always-required sections (a, b)
2. Conditionally-required sections based on flags (c, d, f)
3. Exclusion of unneeded sections (e.g., relocation sections when support_requested is false)

## Retrieved Lessons
- **multi-select-ol12-r05**: Sections a and b are always required. Section f is included when access_slot is present, but its conditional logic requires validation.
- **multi-select-ol12-r11**: Section d is included when company_equipment is true. Section e is included when support_requested is true.
- **multi-select-ol12-r12**: Section f is required when company_equipment is true, regardless of normally_remote status.

## Execution Checklist
1. **Always include sections a and b**:
   - Section a: Use position and start_date from work_order.reference
   - Section b: Use contact_name and contact_email from work_order.reference

2. **Include section c if cohort_training is true**:
   - Use training_session and training_date from work_order.reference

3. **Include section d if company_equipment is true**:
   - Use handover_method and handover_date from work_order.reference

4. **Include section f if company_equipment is true**:
   - Use access_slot from work_order.reference

5. **Exclude section e**:
   - support_requested is false, so relocation sections are not required

6. **Verify field values**:
   - Ensure all fields are sourced directly from work_order.reference
   - Avoid using future dates or incorrect values (e.g., access_slot must match reference)

7. **Submit when all required sections are correctly included**:
   - No duplicate sections
   - All fields correctly populated

## Cautions
- Section f inclusion depends on company_equipment, not normally_remote (contrary to some earlier rules)
- Always validate field values against work_order.reference to avoid reward loss
- Do not include relocation sections (e) when support_requested is false, even if cross_city_move is true
- Conflicting rules exist for section f (normally_remote vs. company_equipment); prioritize company_equipment in this case

Current observations and environment feedback always override this skill.