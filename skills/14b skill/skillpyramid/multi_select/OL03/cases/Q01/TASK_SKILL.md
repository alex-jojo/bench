# Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes and reference data.

## Possible Strategies
Evaluate each catalog section against the employee's flags and reference data to determine inclusion, then write sections with correct field values from the work_order.reference.

## Retrieved Lessons
- **multi-select-ol03-r12**: Sections a (position/start date) and b (contact details) are included regardless of flags. Section e (relocation) is triggered by `support_requested`, and section f (access slot) by `normally_remote`.
- **multi-select-ol03-r05**: Section a is included if `position` and `start_date` are present. Section b is included if `contact_name` and `contact_email` are provided. Section c (training) is included if `cohort_training` is true.
- **multi-select-ol03-r15**: Sections a and b are always required. Section e requires both `cross_city_move` and `support_requested` to be true. Section f is included if `normally_remote` is true.

## Execution Checklist
1. **Parse flags**: Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. **Evaluate section inclusion**:
   - **Section a**: Always required (position/start date present in reference).
   - **Section b**: Always required (contact details present in reference).
   - **Section c**: Include if `cohort_training` is true (currently false, so skip).
   - **Section d**: Include if `company_equipment` is true (currently false, so skip).
   - **Section e**: Include if `support_requested` is true (currently false, so skip).
   - **Section f**: Include if `normally_remote` is true (currently false, so skip).
3. **Write sections**: Use `write_section` with fields from `work_order.reference` for included sections.
4. **Submit**: Call `submit()` when all required sections are correctly included.

## Cautions
- Ensure field values are copied directly from `work_order.reference` without modification.
- If all flags are false, only sections a and b are required, even if other reference data exists.
- Section inclusion depends strictly on flags, not the presence of data in the reference.
- Avoid including sections for which no flags trigger their inclusion (e.g., section d when `company_equipment` is false).

Current observations and environment feedback always override this skill.