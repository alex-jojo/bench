# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections are required in an onboarding letter based on work order flags (cross_city_move, support_requested, etc.) and company policy rules.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Include section e (relocation details) when cross_city_move = true AND support_requested = true
3. Exclude all other sections unless explicitly triggered by flags or reference data
4. Verify all field values are correctly mapped from the work order

## Retrieved Lessons
- From "conditional-onboarding-section-inclusion": Sections a and b are mandatory. Section e is conditionally included based on cross_city_move and support_requested flags.
- From "multi-select-ol10-r08": Section e requires both cross_city_move and support_requested to be true. Sections d and g are not required in this scenario.
- From "multi-select-ol10-r04": Section e is required when cross_city_move is true, but this skill confirms the need for support_requested to be true as well.

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. Write section e with relocation_contact and relocation_deadline from reference data (only if cross_city_move and support_requested are both true)
4. Do not include sections for company equipment, training details, or access slots as they are not triggered by current flags
5. Submit the draft when all required sections are correctly included

## Cautions
- Must strictly follow policy rules to avoid incorrect section inclusion/exclusion
- Verify all field values against work order data to avoid errors
- Avoid duplicate sections even if fields are correct
- Do not assume sections are required unless explicitly triggered by flags or reference data

Current observations and environment feedback always override this skill.