# Onboarding Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on employee attributes and company policy.

## Possible Strategies
1. Parse employee attributes from the work order (e.g., `support_requested`, `normally_remote`, etc.)
2. Evaluate each section's inclusion criteria against these attributes using established rules
3. Write valid sections to the draft using `write_section` with correct field values
4. Submit when all required sections are correctly included

## Retrieved Lessons
- **multi-select-ol03-r12**: When `support_requested` is true, include **section e** (relocation contact and deadline). Sections a (position/start date) and b (contact details) are always required.
- **multi-select-ol03-r15**: Section e is included when `support_requested` is true (even if `cross_city_move` is false). Section f is included when `normally_remote` is true.
- **multi-select-ol03-r02**: Sections a and b are always required. Section e is required if `support_requested` or `cross_city_move` is true. Section f is required if `normally_remote` is true.

## Execution Checklist
1. **Always include sections a and b** (position/start date and contact info) regardless of flags.
2. **Include section e** if `support_requested` is true (relocation contact and deadline).
3. **Include section f** if `normally_remote` is true (access slot).
4. **Exclude other sections** (c, d, g) unless their specific conditions are met (e.g., `cohort_training` for section c, `company_equipment` for section d).
5. **Verify field values** are copied directly from the work order's reference data.
6. **Call `submit()`** only when all required sections are correctly included with no duplicates or missing fields.

## Cautions
- Must strictly follow inclusion rules based on attribute combinations (e.g., section e requires `support_requested` or `cross_city_move`, not just one).
- Duplicate sections or incorrect field values invalidate the letter.
- Submit only when all required sections are correctly included.
- Do not include sections not explicitly required by the rules (e.g., section x was excluded in R02).

Current observations and environment feedback always override this skill.