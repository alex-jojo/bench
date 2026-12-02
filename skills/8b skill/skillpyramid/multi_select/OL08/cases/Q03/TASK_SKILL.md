# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with mandatory and conditional sections based on employee attributes, then submits the completed draft.

## Possible Strategies
1. Reuse always-required sections for all employees (sections a and b)
2. Add conditional sections based on true attributes:
   - Section d (Handover Details) when company_equipment is true
3. Verify all fields match reference data
4. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Info) through reuse
- Add section d (Handover Details) when company_equipment is true
- Ensure no duplicate sections
- Verify field values match reference data exactly

## Execution Checklist
1. Write section "a" with position and start date from reference data
2. Write section "b" with contact name, email, and referral code
3. Write section "d" with handover_method and handover_date when company_equipment is true
4. Confirm no duplicate sections in the draft
5. Call submit() only after all required sections are correctly written

## Cautions
- Do not include sections for false attributes (cross_city_move, support_requested, normally_remote)
- Verify all fields match reference data exactly
- Reserve submit() for the final step only
- Correct field values are critical for success

Current observations and environment feedback always override this skill.