# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required catalog sections for an onboarding work order based on employee profile facts and policy guidelines.

## Possible Strategies
1. Check each catalog entry against the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and policy rules.
2. Use the provided facts to determine which sections are required, untested, or unsupported.
3. Ensure no duplicates or missing requirements in the final selection.

## Retrieved Lessons
- **Onboarding contact (b)** is required for new hires (confirmed by the employee’s start date and new status).
- **Equipment handover (d)** is required because company_equipment is true.
- **Remote access (f)** is implied by normally_remote being true, though the policy does not explicitly tie this to the facts.

## Execution Checklist
- **b (Onboarding contact)**: Required for new hires.
- **d (Equipment handover)**: Required because company_equipment is true.
- **f (Remote access)**: Implied by normally_remote being true, though the policy does not explicitly require it.

## Cautions
- Policy prohibits assuming requirements from option names. Verify each section's dependency on facts explicitly stated in the work order.
- Cross-city move (true) does not necessarily require relocation support (e) if support_requested is false.
- Normally_remote (true) does not automatically require remote access (f) unless explicitly stated in the policy.

Current observations and environment feedback always override this skill.