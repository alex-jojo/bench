# Onboarding Letter Creation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete onboarding letter with required sections based on employee attributes and work order data, ensuring all fields are correctly populated and submitted.

## Possible Strategies
1. Identify mandatory sections (a and b) using core employee details
2. Evaluate conditional attributes to determine additional required sections
3. Write sections with exact field values from reference data
4. Submit the completed letter with all required sections

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Information) from core-employee-details
- Include section d (Company Equipment) when company_equipment is true
- Exclude sections based on attribute values (e.g., section e when support_requested is false)
- Ensure no duplicate sections in the draft

## Execution Checklist
1. Verify company_equipment flag is true (current observation confirms this)
2. Write section "a" with position and start_date from reference data
3. Write section "b" with contact_name and contact_email from reference data
4. Write section "d" with handover_method and handover_date from reference data
5. Confirm no duplicate sections in the draft
6. Call submit() when all required sections are correctly written

## Cautions
- Do not include sections without proper attribute triggers
- Ensure field values match exactly with reference data
- Avoid adding extra or duplicate sections
- Submit only after all required sections are correctly written
- Current observations override all pre-defined rules

Current observations and environment feedback always override this skill.