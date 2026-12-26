# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-multi-select task for determining required onboarding sections (a-y) based on employee attributes and explicit policy rules.

## Possible Strategies
1. Parse employee attributes from work_order.flags
2. Check each catalog entry against policy rules using fact values
3. Add required section IDs to draft only when explicitly justified by policy
4. Submit when all required sections are selected

## Retrieved Lessons
- **onboarding-section-selection-logic**: Provides abstract pattern for conditional section selection. Must strictly follow policy rules, not assumptions about section names.
- **onboarding-section-selection-policy**: Implements attribute-based conditional logic. Each section must be validated independently against policy, not assumed based on name matches.
- **multi-select-ol10-r04**: Demonstrates risks of adding sections (d, x, y) without explicit fact support. Confirmed that `c` and `f` are required only when their respective facts are true.
- **multi-select-ol10-r11**: Shows critical error in omitting `d` when `company_equipment` is true. Also highlights that `x`/`y` should be excluded unless explicitly justified.

## Execution Checklist
1. **Parse employee attributes** from work_order.flags: 
   - cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. **Check each catalog entry** against policy rules:
   - **Training Schedule (c)**: Required only if `cohort_training = true` (not applicable here)
   - **Remote Access (f)**: Required only if `normally_remote = true` (not applicable here)
   - **Equipment Handover (d)**: Required only if `company_equipment = true` (not applicable here)
   - **Relocation Support (e)**: Required only if `cross_city_move = true AND support_requested = true` (not applicable here)
   - **Appointment (a)**, **Onboarding Contact (b)**, **Referral Award (x)**, **Anniversary Benefit (y)**: No explicit policy links to current facts
3. **Add sections to draft** only when explicitly required by policy (none apply here)
4. **Submit** when all required sections are selected (empty draft in this case)

## Cautions
- **Do not assume** section requirements based on name matches (e.g., "Relocation Support" for cross-city moves without explicit policy)
- **Verify each catalog entry** independently against policy rules
- **Avoid adding sections** (like x/y) without explicit fact support
- **Empty draft is valid** if no sections are required by policy

Current observations and environment feedback always override this skill.