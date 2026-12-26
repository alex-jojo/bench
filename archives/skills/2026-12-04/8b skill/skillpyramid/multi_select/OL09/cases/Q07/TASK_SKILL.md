# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, ensuring correct field values from reference data.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact info
2. Include conditional sections based on cross_city_move and other attributes
3. Validate all sections against reference data for accuracy

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Info) through reuse
- For cross_city_move=true, include section g (Handover) with handover details
- Avoid sections requiring support_requested=true or company_equipment=true when false
- Ensure no duplicate sections and verify field values match reference data

## Execution Checklist
1. Reuse always-required-sections-a-b for sections a and b with:
   - Position: Project Analyst
   - Start Date: 2027-02-22
   - Contact Name: Robin Hale
   - Contact Email: robin.hale@example.org

2. Write section "g" (Handover) with:
   - Handover Method: desk pickup
   - Handover Date: 2027-02-19

3. Verify no other sections (c, d, e, f) are included since:
   - cohort_training=false
   - support_requested=false
   - company_equipment=false
   - normally_remote=false

4. Submit the completed letter with exactly sections a, b, and g

## Cautions
- Do not include sections requiring support_requested=true or company_equipment=true
- Ensure handover details match reference data exactly
- Avoid adding sections not covered by policy rules
- Verify no duplicate sections in the draft

Current observations and environment feedback always override this skill.