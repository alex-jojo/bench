# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters using conditional section inclusion based on work order flags and reference data.

## Possible Strategies
1. Parse work order flags and reference data
2. Apply company policy to determine required sections
3. Write each required section with correct field values
4. Submit the complete draft

## Retrieved Lessons
- **multi-select-ol05-r06**: Sections a (position/start date), b (contact info), d (handover method/date), and f (access slot) are always required. Section e (relocation) is included only if `cross_city_move` is true.
- **multi-select-ol05-r08**: Sections are included based on presence of fields in reference data, not directly on flags. `company_equipment` and `normally_remote` may influence other sections not tested here.
- **multi-select-ol05-r13**: Section y (benefit name) is excluded when `support_requested` is true, even if `benefit_name` is present in reference data.

## Execution Checklist
1. **Always include**:
   - Section a: Use `position` and `start_date` from reference data.
   - Section b: Use `contact_name` and `contact_email` from reference data.
   - Section d: Use `handover_method` and `handover_date` from reference data if present.
   - Section f: Use `access_slot` from reference data if present.

2. **Conditionally include**:
   - Section e (relocation): Only include if `cross_city_move` is true.
   - Section x (referral code): Exclude if `support_requested` is true.

3. **Exclude**:
   - Sections not explicitly required by policy or reference data (e.g., equipment, training, benefits).

4. **Verify**:
   - Ensure no duplicate sections are added.
   - Confirm all fields are directly copied from reference data.

## Cautions
- Must strictly follow the company's section inclusion policy to avoid incorrect omissions or inclusions.
- Field values must be directly copied from the work order's reference object.
- Duplicate sections will fail the task.
- Flags like `company_equipment` or `normally_remote` may influence sections not tested in this episode.

Current observations and environment feedback always override this skill.