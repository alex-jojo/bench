# Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes and reference data fields

## Possible Strategies
1. Always include sections a (position/start date), b (contact info), and f (access slot)
2. Include section d (handover method/date) when handover_method and handover_date are present in reference
3. Include section e (relocation contact/deadline) when cross_city_move and support_requested are both true
4. Include section c (training details) when training_session and training_date are present in reference

## Retrieved Lessons
- From multi-select-ol05-r07: Section e is included when cross_city_move and support_requested are both true
- From multi-select-ol05-r17: Sections a and b are always required, section d is included when company_equipment is true (but reference data may override this)
- From multi-select-ol05-r06: Section f is required when training_date is specified, section e is required when cross_city_move is true

## Execution Checklist
1. Verify always-required sections (a, b, f) are included using fields from reference data
2. Check for handover_method and handover_date in reference to include section d
3. Confirm cross_city_move and support_requested are both true to include section e
4. Validate training_session and training_date presence in reference to include section c
5. Write each section with exact field values from work_order.reference
6. Submit when all required sections are correctly included without duplicates

## Cautions
- Avoid including sections not supported by reference data fields
- Never assume flag-driven inclusion without explicit reference data
- Ensure section e is only included when both cross_city_move and support_requested are true
- Verify training details section (c) is included when training_session and training_date are present
- Strictly follow inclusion policy to avoid duplicate sections or missing required fields

Current observations and environment feedback always override this skill.