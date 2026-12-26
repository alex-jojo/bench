# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in an onboarding letter based on employee attributes (work_order.flags) and reference data fields, using conditional rules derived from historical patterns.

## Possible Strategies
1. **Always include** sections a (position/start date) and b (contact info) as they are required unconditionally.
2. **Conditionally include** sections based on flags:
   - Section e (relocation info) when `cross_city_move` is true
   - Section f (access slot) when `normally_remote` is false
3. **Exclude** sections not triggered by flags or missing reference data fields.

## Retrieved Lessons
- From **multi-select-ol06-r10**: Section e is required when `cross_city_move` is true (confirmed by presence of relocation_contact and deadline in reference).
- From **multi-select-ol06-r14**: Sections a and b are always required, while section e is excluded when `cross_city_move` is false.
- From **multi-select-ol06-r20**: Section f is included when `normally_remote` is false (confirmed by access_slot in reference).

## Execution Checklist
1. **Parse work_order.flags**:
   - `cross_city_move`: true → include section e
   - `normally_remote`: false → include section f
   - `support_requested`: false → exclude section e (but overridden by cross_city_move)
2. **Write required sections**:
   - **Section a**: Use position/start_date from reference
   - **Section b**: Use contact_name/contact_email from reference
   - **Section e**: Use relocation_contact/relocation_deadline from reference
   - **Section f**: Use access_slot from reference
3. **Verify no duplicates** (each section written exactly once)
4. **Submit** when all required sections are correctly included

## Cautions
- Do not assume flag-based exclusions without explicit policy confirmation (e.g., `company_equipment` may affect other sections not tested here).
- Ensure all fields are copied verbatim from `work_order.reference` to avoid value errors.
- Respect the 12-call episode limit by avoiding redundant writes or submissions.

Current observations and environment feedback always override this skill.