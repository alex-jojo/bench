# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values from the reference data.

## Possible Strategies
1. **Evaluate cohort_training flag**: Include section a (position/start date) if true.
2. **Assess cross_city_move and support_requested**: Include section e (relocation details) if cross_city_move is true and support_requested is true.
3. **Check normally_remote and company_equipment**: Include section f (access slot, referral code, benefit name) if normally_remote is false.
4. **Verify always-required sections**: Always include section b (contact info).

## Retrieved Lessons
- **multi-select-ol12-r15**: Onboarding letter inclusion rules (cohort_training → section a, support_requested → section e, normally_remote → section f).
- **multi-select-ol12-r13**: Work order flag analysis (cross_city_move → section d, support_requested → section e).
- **multi-select-ol12-r14**: Attribute-based section selection (always include section b).

## Execution Checklist
1. **Check cohort_training**: If true, write section a with position and start date from reference.
2. **Check cross_city_move**: If true, write section d with handover method and date from reference.
3. **Check support_requested**: If true, write section e with relocation contact and deadline from reference.
4. **Check normally_remote**: If false, write section f with access slot, referral code, and benefit name from reference.
5. **Always include section b**: Write contact info (name and email) from reference.
6. **Verify all fields**: Ensure each section's fields match the reference data exactly.

## Cautions
- Ensure no duplicate sections are added.
- Verify that all field values match the reference data exactly.
- Follow the fixed policy for section inclusion based on attributes.
- If a section is excluded due to policy, do not include it even if reference data contains fields.
- Current observations and environment feedback always override this skill.