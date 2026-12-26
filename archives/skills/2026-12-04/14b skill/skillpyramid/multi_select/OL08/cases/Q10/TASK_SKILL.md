# Evaluate Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by evaluating work order flags against predefined section inclusion rules to determine required sections.

## Possible Strategies
1. Use flag evaluation logic to determine required sections (a, b, c, e) based on current work order flags
2. Write each required section with fields populated from work_order.reference
3. Submit final draft with all required sections

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion**: Provides core logic for evaluating flag-based section inclusion rules. Always include sections a and b. Include section c if cohort_training is true. Include section e if support_requested is true.
- **multi-select-ol08-r18**: Confirms section d is not required when company_equipment is false. Section f is not required when normally_remote is false despite access_slot presence in reference data.

## Execution Checklist
1. Confirm always-required sections a (position/start date) and b (contact info) are included
2. Check if cohort_training is true → include section c (training details)
3. Check if support_requested is true → include section e (relocation details)
4. Verify company_equipment is false → exclude section d (equipment issuance)
5. Confirm normally_remote is false → exclude section f (access slot)
6. Write each required section with fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section e: relocation_contact, relocation_deadline
7. Call submit() when all required sections are correctly written

## Cautions
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Field values must be copied directly from work_order.reference
- Section inclusion depends on exact flag combinations per policy

Current observations and environment feedback always override this skill.