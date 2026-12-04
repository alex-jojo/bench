# Evaluate Section Inclusion for Onboarding

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters using work order flags and predefined inclusion policies

## Possible Strategies
1. Use flag evaluation rules to determine required sections
2. Write required sections with exact field values from reference data
3. Submit draft when all required sections are correctly included

## Retrieved Lessons
- evaluate-flags-for-section-inclusion provides core logic for determining section inclusion based on flag combinations
- multi-select-ol08-r08/multi-select-ol08-r17 show implementation patterns for flag-based section selection

## Execution Checklist
1. Confirm always-required sections a (position/start date) and b (contact info) are included
2. Check if cohort_training is true → include section c (training details)
3. Verify company_equipment is false → exclude section d (equipment)
4. Confirm cross_city_move and support_requested are false → exclude section e (relocation)
5. Validate normally_remote is false → exclude section f (access slot)
6. Write sections a, b, and c with exact fields from work_order.reference
7. Submit draft when all required sections are correctly included

## Cautions
- Must ensure field values are copied exactly from reference data
- Avoid adding sections not required by policy rules
- Section inclusion depends on flag states and predefined policies
- Always verify section fields match reference data exactly

Current observations and environment feedback always override this skill.