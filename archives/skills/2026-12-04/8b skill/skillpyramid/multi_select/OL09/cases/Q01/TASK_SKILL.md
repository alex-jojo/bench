# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter by including required sections based on employee attributes, using reference data for field values, and submitting the completed draft.

## Possible Strategies
1. Include always-required sections a and b via reuse
2. Evaluate flag states to determine conditional sections
3. Write sections with correct field values from reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Always include sections a and b for position/start date and contact information
- Conditional sections depend on flag states (cross_city_move, support_requested, etc.)
- Use reference data for exact field values
- Avoid duplicates and ensure correct section inclusion based on flag combinations

## Execution Checklist
1. Verify all flags are false (cohort_training=false, company_equipment=false, cross_city_move=false, support_requested=false, normally_remote=false)
2. Write section "a" (Position & Start Date) with:
   - Position: Project Analyst
   - Start Date: 2027-01-11
3. Write section "b" (Contact Information) with:
   - Contact Name: Sam Dale
   - Contact Email: sam.dale@example.org
4. Confirm no conditional sections are required (all flags are false)
5. Call submit() when draft contains exactly sections a and b with correct fields

## Cautions
- No conditional sections are needed with all flags false
- Ensure reference data fields match exactly
- Do not add extra sections when flags are false
- Verify section a and b are included exactly once

Current observations and environment feedback always override this skill.