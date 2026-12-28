# Onboarding Sections for OL08 Work Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
1. Evaluate each section's applicability using fact-based rules and policy guidelines.
2. Check dependencies on the five provided facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
3. Follow explicit policy rules rather than assuming requirements from section names.

## Retrieved Lessons
- **Relocation Support (e):** Required when support_requested is true.
- **Equipment Handover (d):** Required when company_equipment is true.
- **Appointment (a):** Included for onboarding letter preparation, even without explicit policy ties.
- **Remote Access (f):** Required when normally_remote is true.

## Execution Checklist
- **cohort_training** is true → **Training schedule (c)** may be included but is untested.
- **company_equipment** is true → **Equipment handover (d)** is required.
- **cross_city_move** is true and **support_requested** is true → **Relocation support (e)** is required.
- **normally_remote** is true → **Remote access (f)** is required.
- **Appointment (a)** is included for onboarding letter preparation.
- **Onboarding contact (b)**, **Referral award (x)**, and **Anniversary benefit (y)** are untested and excluded.

## Cautions
- Avoid assuming requirements based solely on section names.
- Follow explicit policy rules rather than inferred needs.
- Policy may allow sections independently of facts (e.g., equipment handover regardless of issuance).
- Ambiguities in policy require careful evaluation of facts and evidence.