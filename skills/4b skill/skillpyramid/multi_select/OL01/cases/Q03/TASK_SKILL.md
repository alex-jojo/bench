# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Evaluate employee attributes** (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections.
2. **Apply the fixed policy** to map attributes to sections (e.g., company_equipment = true → include section d).
3. **Validate fields** from the reference data for included sections.
4. **Exclude sections** when attributes do not trigger inclusion (e.g., cohort_training = false → exclude section c).

## Retrieved Lessons
- **Always required sections**: a (position/start date), b (contact info).
- **Conditional inclusion**: d (handover) when cross_city_move = false, f (access slot) when normally_remote = true.
- **Relocation sections**: e (relocation) only when support_requested = true and cross_city_move = true.

## Execution Checklist
- **Section a**: Include position and start_date from reference.
- **Section b**: Include contact_name and contact_email from reference.
- **Section d**: Include handover_method and handover_date from reference.
- **Section f**: Exclude if normally_remote = false (current case).
- **Section e**: Exclude if support_requested = false (current case).

## Cautions
- Ensure sections not required by policy are excluded.
- Verify field values match work order data exactly.
- Relocation sections (e) are required only when support_requested = true and cross_city_move = true.
- Benefits sections (g) are included only if company_equipment = true, as per the reference.

Current observations and environment feedback always override this skill.