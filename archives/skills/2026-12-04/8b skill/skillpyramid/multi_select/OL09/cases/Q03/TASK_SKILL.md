# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, focusing on company equipment when applicable.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Include conditional sections based on attribute values
3. Validate all sections against reference data before submission

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Info) through reuse
- Write section d (Handover Method & Date) when company_equipment is true
- Verify field values match reference data exactly
- Avoid duplicate sections and ensure correct attribute triggers

## Execution Checklist
1. Reuse always-required-sections-a-b for position/start date and contact info
2. Check company_equipment flag in work_order.flags
3. If company_equipment is true:
   - Write section "d" with handover_method and handover_date from reference
4. Validate all sections have correct field values from reference data
5. Submit the draft when all required sections are present with correct values

## Cautions
- Ensure section d is only included when company_equipment is true
- Verify handover_method and handover_date match reference data exactly
- Avoid adding sections not covered by policy rules
- Do not include sections when their attribute conditions are not met

Current observations and environment feedback always override this skill.