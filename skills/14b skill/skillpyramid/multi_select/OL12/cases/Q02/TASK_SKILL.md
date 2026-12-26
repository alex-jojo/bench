# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding sections one at a time based on evidence. Prioritize policy over intuitive assumptions and avoid name-based assumptions.

## Retrieved Lessons
- **multi-select-ol12-r17**: Focus on fact-catalog alignment despite name matching. Section 'a' (Appointment) was rewarded in a new role context, suggesting it may be a universal requirement.
- **multi-select-ol12-r09**: Prioritize policy over intuitive assumptions. Sections 'c' (Training schedule) and 'e' (Relocation support) were linked to 'cohort_training' and 'support_requested' respectively, even when not explicitly stated in policy.
- **multi-select-ol12-r03**: Systematic evaluation of each catalog entry. Sections like 'c' (Training schedule) were required when 'cohort_training' was true, while 'd' (Equipment handover) was untested when 'company_equipment' was false.

## Execution Checklist
1. **Check 'c' (Training schedule)**: Required when `cohort_training` is true. Add 'c' as it aligns with the current profile.
2. **Check 'a' (Appointment)**: Based on retrieved examples, 'a' is often required for new roles. Add 'a' to ensure compliance with observed patterns.
3. **Verify other sections**: 
   - 'd' (Equipment handover): Not required as `company_equipment` is false.
   - 'e' (Relocation support): Not required as `support_requested` is false.
   - 'x' (Referral award) and 'y' (Anniversary benefit): Not required as `cross_city_move` and `support_requested` are false.
4. **Submit**: Ensure draft contains exactly 'a' and 'c' with no duplicates.

## Cautions
- Avoid assuming section requirements based solely on name matches.
- Strictly follow company policy rules and only add sections with explicit evidence from facts or reference material.
- Ensure no duplicate entries in the draft. If task success is not achieved, re-evaluate sections based on additional policy insights.

Current observations and environment feedback always override this skill.