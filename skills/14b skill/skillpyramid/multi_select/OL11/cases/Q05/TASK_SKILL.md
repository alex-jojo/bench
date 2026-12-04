# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-section-inclusion based on work order flags (normally_remote, cohort_training, etc.) and exact field value matching from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Include training details if cohort_training is true
3. Include access slot if normally_remote is true or cohort_training is true
4. Exclude equipment handover (company_equipment is false)
5. Exclude relocation info (cross_city_move and support_requested are false)

## Retrieved Lessons
- **onboarding-letter-section-logic**: Provides core logic for conditional section inclusion based on attributes
- **multi-select-ol11-r05**: Confirms position/start date (section a) and contact details (section b) are always required
- **multi-select-ol11-r18**: Validates access slot (section f) is included when cohort_training is true
- **multi-select-ol11-r20**: Emphasizes exact field value matching from reference data
- **multi-select-ol11-r03**: Confirms training details (section c) are required when cohort_training is true

## Execution Checklist
1. **write_section("a", {position: "Design Assistant", start_date: "2027-02-08"})** - Mandatory section with reference values
2. **write_section("b", {contact_name: "Casey Moss", contact_email: "casey.moss@example.org"})** - Mandatory section with reference values
3. **write_section("c", {training_session: "TR-4803", training_date: "2027-02-09"})** - Conditional on cohort_training=true
4. **write_section("f", {access_slot: "2027-02-08 11:00 UTC"})** - Conditional on normally_remote=true and cohort_training=true
5. **submit()** - After all required sections are correctly included

## Cautions
- Duplicate sections earn zero credit
- Field values must match reference data exactly (even if section is correctly included)
- Section inclusion depends on up to two attributes per section
- Always include mandatory sections regardless of attribute values
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.