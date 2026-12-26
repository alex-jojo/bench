# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-section-inclusion for onboarding letters based on employee attributes and company policy.

## Possible Strategies
Evaluate each catalog section against policy rules using the following logic:
1. Always include sections a (position/start date), b (contact info), d (handover method/date), and f (access slot) based on observed inclusion rules.
2. Include section d when `normally_remote` is true (confirmed by trajectory R06).
3. Include section f when `training_date` is specified in the reference data (confirmed by trajectory R06).
4. Exclude relocation support sections (e.g., relocation contact/deadline) when `support_requested` is false (confirmed by trajectory R03).

## Retrieved Lessons
- multi-select-ol05-r06: Sections a, b, d, and f are always required when their corresponding reference data is present. Section d is required when `normally_remote` is true.
- multi-select-ol05-r17: Section d is conditionally included based on `company_equipment` or `normally_remote` flags.
- multi-select-ol05-r08: Sections are included based on presence of reference data fields, not directly on flags.

## Execution Checklist
1. Parse work_order flags and reference data.
2. Include section a with position and start_date from reference.
3. Include section b with contact_name and contact_email from reference.
4. Include section d with handover_method and handover_date from reference when `normally_remote` is true.
5. Include section f with access_slot from reference when training_date is present.
6. Exclude section e (relocation support) when `support_requested` is false.
7. Do not include sections for equipment or training unless their corresponding flags are true and reference data fields exist.
8. Write each required section using `write_section(section, fields)` with exact field values from the work_order.
9. Call `submit()` when all required sections are correctly included.

## Cautions
- Must strictly follow company policy rules for section inclusion; incorrect field values invalidate sections even if section IDs are correct.
- Single episode observations may not confirm always/never rules; rely on multiple trajectories for definitive rules.
- Avoid assuming flag-driven inclusion without explicit reference data for corresponding sections.

Current observations and environment feedback always override this skill.