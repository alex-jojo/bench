# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags.

## Possible Strategies
1. **Evaluate support_requested flag**: Include section `e` (relocation details) when `support_requested` is true.
2. **Check cohort_training, company_equipment, cross_city_move, and normally_remote attributes**: Include sections based on policy rules.
3. **Map to required sections using policy rules**: Always required sections (a, b) and conditional sections (e).

## Retrieved Lessons
- **multi-select-ol07-r03**: Include section `e` when `support_requested` is true, regardless of `cross_city_move`.
- **multi-select-ol07-r10**: Exclude section `d` when `company_equipment` is false and `cross_city_move` is false.
- **multi-select-ol07-r13**: Always include sections `a` and `b` for position/start date and contact info.

## Execution Checklist
- **Section a (Position/Start Date)**: Always required. Include `position` and `start_date`.
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email`.
- **Section e (Relocation)**: Required when `support_requested` is true. Include `relocation_contact` and `relocation_deadline`.

## Cautions
- Ensure sections are only included if they apply to the employee's specific case.
- Verify field values match the reference data exactly.
- Do not include sections not explicitly required by the policy or attributes.