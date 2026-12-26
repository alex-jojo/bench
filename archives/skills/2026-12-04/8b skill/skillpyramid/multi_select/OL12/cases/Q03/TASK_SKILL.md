# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Include mandatory sections via reused skill for position/start date and contact info
2. Add conditional sections based on attribute values:
   - Section G (Benefit Name) when company_equipment is true
3. Validate all sections against reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Mandatory sections (Position/Start Date, Contact Info) are always required
- Section G (Benefit Name) is required when company_equipment is true
- No other sections are needed given the current attribute values

## Execution Checklist
- [ ] Verify company_equipment flag is true (current observation confirms true)
- [ ] Include mandatory sections via reused skill
- [ ] Add Section G with benefit_name from reference data
- [ ] Confirm no other sections are required based on attribute values
- [ ] Validate all fields match reference data exactly
- [ ] Call submit() when all required sections are correctly included

## Cautions
- Do not include sections for attributes that are false
- Ensure benefit_name field matches reference data exactly
- Avoid duplicate sections
- Only include Section G when company_equipment is true
- Verify all mandatory sections are included via the reused skill

Current observations and environment feedback always override this skill.