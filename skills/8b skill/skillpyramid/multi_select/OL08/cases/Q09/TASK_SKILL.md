# Onboarding Letter Section Inclusion for Cross-City Moves with Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates onboarding letters with required sections when cross_city_move and support_requested flags are true, using reference data for field values.

## Possible Strategies
1. Reuse always-required sections for position/start date and contact information
2. Include relocation info section when cross_city_move is true
3. Add support details section when support_requested is true
4. Verify all fields match reference data before submission

## Retrieved Lessons
- Use always-required-sections for foundational content (sections a and b)
- Include section D (handover details) for cross_city_move=true
- Add section E (relocation info) when support_requested=true
- Ensure no duplicate sections and verify field values match reference data

## Execution Checklist
1. Write section "a" with position and start date from reference data
2. Write section "b" with contact name and email from reference data
3. If cross_city_move is true, write section "d" with handover_method and handover_date
4. If support_requested is true, write section "e" with relocation_contact and relocation_deadline
5. Confirm all sections have correct fields from reference data
6. Submit the completed letter when all required sections are included

## Cautions
- Do not add extra sections beyond those specified by the flags
- Verify field values exactly match reference data
- Ensure sections are included only when their trigger conditions are met
- Reserve one call for submit after confirming all sections are correctly written

Current observations and environment feedback always override this skill.