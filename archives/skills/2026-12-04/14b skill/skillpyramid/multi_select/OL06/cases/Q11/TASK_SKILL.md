# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy: Determine required sections for onboarding letters based on work order flags and reference data fields using established rules from retrieved skills.

## Possible Strategies
1. **Always include sections a and b** (position/start date, contact info) as they are required unconditionally.
2. **Conditionally include sections d and f** based on work order flags:
   - Section d (handover method/date) when `company_equipment` is true
   - Section f (access slot) when `normally_remote` is true
3. **Exclude section e** (relocation info) when `support_requested` is false, despite `cross_city_move` being true, as per multi-select-ol06-r20 rules.

## Retrieved Lessons
- **onboarding-section-inclusion-policy**: Confirms sections a and b are always required, and section e is conditionally required based on `support_requested`.
- **multi-select-ol06-r20**: Establishes that section e is included when `support_requested` is true, and section f is included when `normally_remote` is false (but this contradicts other skills).
- **multi-select-ol06-r14**: Suggests that `cross_city_move` may influence section e inclusion, but evidence is conflicting.

## Execution Checklist
1. **Include sections a and b** unconditionally using fields from work_order.reference:
   - `position`, `start_date` for section a
   - `contact_name`, `contact_email` for section b
2. **Include section d** if `company_equipment` is true:
   - Use `handover_method`, `handover_date` from reference
3. **Include section f** if `normally_remote` is true:
   - Use `access_slot` from reference
4. **Exclude section e** since `support_requested` is false, even though `cross_city_move` is true
5. **Do not include sections c, x, or g** as their triggering flags are false and no explicit policy requires them

## Cautions
- Conflicting rules exist between skills regarding section e inclusion (based on `support_requested` vs `cross_city_move`). Follow multi-select-ol06-r20's rule for `support_requested`.
- Section f inclusion depends on `normally_remote` being true, not false as suggested by multi-select-ol06-r20. Verify with current observation.
- Always validate field values directly from work_order.reference without modification.

Current observations and environment feedback always override this skill.