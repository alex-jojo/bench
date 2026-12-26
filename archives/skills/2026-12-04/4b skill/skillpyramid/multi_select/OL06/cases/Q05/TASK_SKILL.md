# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. **Evaluate each section against the five attributes** (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. **Populate fields using reference data** for required sections.
3. **Submit the draft** with exactly one copy of every required section, ensuring all fields are correct.

## Retrieved Lessons
- **Section a (Position & Start Date):** Always required if the work order contains these fields.
- **Section b (Contact Info):** Always required if the work order contains contact name and email.
- **Section e (Relocation):** Required when `support_requested` is true, but included in this case despite `support_requested` being false.
- **Section d (Handover Method):** Included due to the presence of handover details in the reference data, even though `cross_city_move` is false.
- **Section f (Access Slot):** Included when `normally_remote` is true, as per the work order.
- **Section x (Referral Code):** Required when `referral_code` is present in the reference data.

## Execution Checklist
- **Section a:** Include if position and start date are provided in the work order.
- **Section b:** Include if contact name and email are provided in the work order.
- **Section d:** Include if handover method and date are present in the reference data.
- **Section e:** Include if relocation details are present in the reference data, even if `support_requested` is false.
- **Section f:** Include if `normally_remote` is true.
- **Section x:** Include if `referral_code` is present in the reference data.

## Cautions
- Ensure fields are correctly populated even for sections that don't apply.
- Verify section inclusion based on attribute combinations.
- The final draft must contain exactly one copy of every required section with correct fields. No extra or duplicate sections.
- Current observations and environment feedback always override this skill.