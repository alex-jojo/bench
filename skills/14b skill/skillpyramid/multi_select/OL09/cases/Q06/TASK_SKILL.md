# Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Section Inclusion for onboarding letters based on employee attributes (normally_remote, cohort_training, company_equipment, cross_city_move, support_requested).

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they are universally required.
2. Include section d (handover method/date) only when company_equipment is true.
3. Include section c (training details) only when cohort_training is true.
4. Exclude relocation-related sections when cross_city_move is false, even if support_requested is true.
5. Verify field values against reference data before writing sections.

## Retrieved Lessons
- From multi-select-ol09-r14: Sections a and b are always required regardless of attributes. Section d is conditionally required based on company_equipment.
- From multi-select-ol09-r15: When cohort_training is true, section c must be included. Normally_remote status does not directly affect section inclusion unless tied to specific attributes.
- From multi-select-ol09-r02: Normally_remote status may influence section inclusion patterns, but must be evaluated against explicit policy rules.

## Execution Checklist
1. Parse work_order.flags for employee attributes:
   - normally_remote: true (current profile)
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false

2. Evaluate section inclusion:
   - **Section a** (position/start_date): Always required ✅
   - **Section b** (contact details): Always required ✅
   - **Section c** (training details): Required only if cohort_training is true ❌
   - **Section d** (handover method/date): Required only if company_equipment is true ❌
   - **Section e** (relocation details): Required only if cross_city_move is true ❌
   - **Section x** (referral code): Not required when support_requested is false and cross_city_move is false ✅

3. Write required sections with correct fields:
   - write_section("a", {"position": "Design Assistant", "start_date": "2027-02-15"})
   - write_section("b", {"contact_name": "Sam Dale", "contact_email": "sam.dale@example.org"})

4. Submit when all required sections are correctly included:
   - submit()

## Cautions
- Incorrect field values (e.g., mismatched dates or names) will invalidate sections even if they are correctly included.
- Do not include sections based on untested attribute combinations (e.g., normally_remote with other flags).
- A single example cannot confirm universal rules; always verify against current policy.

Current observations and environment feedback always override this skill.