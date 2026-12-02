# Onboarding Letter Section Inclusion Policy Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a framework for determining which sections of an onboarding letter are required based on employee attributes: cohort_training, cross_city_move, support_requested, and normally_remote.

## Possible Strategies
1. Evaluate the five attributes to determine required sections.
2. Include sections based on the following rules:
   - **Always required**: Position/start_date (section a), contact info (section b).
   - **Conditional on attributes**:
     - `cohort_training` → Training session (section c).
     - `cross_city_move` → Handover method/date (section d), relocation contact/deadline (section e).
     - `support_requested` → Relocation contact/deadline (section e).
     - `normally_remote` → Access slot (section f).
     - `company_equipment` → Equipment details (section g).
   - **Excluded if attributes are false**: Sections related to attributes not met (e.g., no cross-city move → no relocation sections).
3. Ensure no duplicate sections and that all required sections are included.

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a) and contact info (section b) are universally required.
- **Conditional inclusion**: `cross_city_move` (true) and `support_requested` (true) necessitate section e (relocation contact/deadline). `cohort_training` (true) requires section c (training session).
- **Excluded sections**: `normally_remote` (false) and `company_equipment` (false) mean sections f and g are not required.

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Use `position` and `start_date` from reference.
2. **Section b (Contact Info)**: Always required. Use `contact_name` and `contact_email`.
3. **Section c (Training Session)**: Required if `cohort_training` is true. Use `training_session` and `training_date`.
4. **Section d (Handover Method/Date)**: Required if `cross_city_move` is true. Use `handover_method` and `handover_date`.
5. **Section e (Relocation Contact/Deadline)**: Required if `cross_city_move` and `support_requested` are true. Use `relocation_contact` and `relocation_deadline`.

## Cautions
- **Avoid duplicates**: Ensure each required section is included exactly once.
- **Field accuracy**: Verify that all fields in included sections match the reference data.
- **Unresolved cases**: Policy may not cover all scenarios (e.g., equipment details for `company_equipment`).
- **Current observations override**: Always prioritize the latest observation data over prior assumptions.

Current observations and environment feedback always override this skill.