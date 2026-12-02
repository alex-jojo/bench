# Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections are required for an onboarding letter based on the employee's attributes and company policy, then write them with accurate fields from the work order.

## Possible Strategies
1. Always include sections a (position/start date), b (contact info), and d (handover details) as they are universally required.
2. Include section f (access slot) when `normally_remote` is true.
3. Exclude sections related to equipment issuance (if `company_equipment` is false) and relocation support (if `cross_city_move` and `support_requested` are false).
4. Verify field values directly from the work order's reference data to avoid errors.

## Retrieved Lessons
- From multi-select-ol01-r01: Sections a, b, and d are always required regardless of attributes.
- From multi-select-ol01-r02: Section f is required when `normally_remote` is true, and sections like x (referral code) are excluded when `support_requested` is false.
- From multi-select-ol01-r20: A single incorrect field (e.g., wrong access slot date) invalidates the entire letter, so field values must be copied exactly from the work order.

## Execution Checklist
1. Parse the work order's flags and reference data.
2. Write section a with position and start_date from reference.
3. Write section b with contact_name and contact_email from reference.
4. Write section d with handover_method and handover_date from reference.
5. If `normally_remote` is true, write section f with access_slot from reference.
6. Exclude sections related to equipment, training, or relocation since their flags are false.
7. Ensure no duplicate sections are added.
8. Submit when all required sections are correctly included.

## Cautions
- Always copy field values directly from the work order's reference data to avoid errors.
- Do not include sections for equipment, training, or relocation when their corresponding flags are false.
- Avoid duplicate sections, as they earn zero credit.
- Follow the 12-call episode limit and submit only when all required sections are correct.

Current observations and environment feedback always override this skill.