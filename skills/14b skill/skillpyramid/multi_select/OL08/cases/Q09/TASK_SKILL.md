# Onboarding Letter Section Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by evaluating work order flags against predefined section inclusion rules and populating fields from reference data.

## Possible Strategies
1. Use shared `evaluate-flags-for-section-inclusion` logic to determine required sections
2. Always include sections a (position/start date) and b (contact info)
3. Include section d (handover method/date) when reference data contains handover details
4. Include section e (relocation details) when support_requested or cross_city_move is true
5. Include section f (access slot) when access_slot is present in reference data

## Retrieved Lessons
- Always-required sections a and b must be included regardless of flags
- Section e is triggered by either cross_city_move or support_requested being true
- Section d is included when handover_method and handover_date exist in reference data
- Section f is required when access_slot is present in reference data, independent of normally_remote flag
- Fields must be directly copied from work_order.reference without modification

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. Write section d with handover_method and handover_date from reference
4. Write section e with relocation_contact and relocation_deadline from reference
5. Write section f with access_slot from reference
6. Submit when all required sections are correctly included

## Cautions
- Never modify field values - copy them directly from work_order.reference
- Avoid duplicate sections by strictly following inclusion rules
- Verify section e is included for both cross_city_move and support_requested flags
- Confirm section f is included when access_slot exists in reference data
- Always check for presence of handover details before including section d

Current observations and environment feedback always override this skill.