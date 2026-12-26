# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in onboarding letters based on work order flags (cross_city_move, support_requested, etc.) and reference data fields, leveraging rules from provisional skills.

## Possible Strategies
1. **Always include sections a and b** (position/start date and contact info) regardless of flags.
2. **Include section e** (relocation info) when `support_requested` is true.
3. **Include section f** (access slot) when `normally_remote` is false.
4. **Exclude other sections** unless explicitly required by flags and confirmed by reference data.

## Retrieved Lessons
- **multi-select-ol06-r20**: Confirms sections a and b are always required, and section e is included when `support_requested` is true. Section f is included when `normally_remote` is false.
- **multi-select-ol06-r14**: Reinforces that sections a and b are always required. Section e is not required when `cross_city_move` is false, but this case has `cross_city_move` true.
- **onboarding-section-inclusion-policy**: Integrates rules for conditional inclusion of sections based on flags and reference data.

## Execution Checklist
1. **Parse work order flags**: Confirm `cross_city_move: true`, `support_requested: true`, `normally_remote: false`.
2. **Write section a** (position/start date) with fields from reference.
3. **Write section b** (contact details) with fields from reference.
4. **Write section e** (relocation info) because `support_requested: true` and reference contains `relocation_contact` and `relocation_deadline`.
5. **Write section f** (access slot) because `normally_remote: false` and reference contains `access_slot`.
6. **Exclude other sections** (e.g., training, equipment, referral code) as they are not conditionally required by flags or reference data.
7. **Call submit()** when all required sections are correctly written.

## Cautions
- **Avoid duplicates**: Ensure each section is written exactly once.
- **Match fields exactly**: Use values from the work order's reference data (e.g., `relocation_deadline` must be "2027-03-15").
- **Follow 12-call limit**: Reserve one call for `submit()` and avoid unnecessary operations.
- **Do not assume**: Only include sections explicitly required by flags and reference data (e.g., no evidence supports including referral code here).

Current observations and environment feedback always override this skill.