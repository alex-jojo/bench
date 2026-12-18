# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Check if the employee requires training schedule (c) based on cohort_training
2. Verify if relocation support (e) is needed for cross_city_move and support_requested
3. Confirm if appointment (a) and onboarding contact (b) are always required
4. Evaluate equipment handover (d) based on company_equipment status
5. Exclude sections not supported by explicit policy rules

## Retrieved Lessons
- **Appointment (a)** is always required for onboarding (confirmed by multiple trajectories)
- **Onboarding contact (b)** is always required for onboarding (confirmed by multiple trajectories)
- **Training schedule (c)** is required when cohort_training is true (explicit policy rule)
- **Relocation support (e)** is required when cross_city_move or support_requested is true (explicit policy rule)
- **Equipment handover (d)** is only required when company_equipment is true (explicit policy rule)

## Execution Checklist
1. Add section 'a' (Appointment) - Always required
2. Add section 'b' (Onboarding contact) - Always required
3. Add section 'c' (Training schedule) - Required due to cohort_training = true
4. Add section 'e' (Relocation support) - Required due to cross_city_move = true and support_requested = true
5. Do not add 'd' (Equipment handover) - company_equipment = false
6. Do not add 'f' (Remote access) - normally_remote = false
7. Do not add 'x' (Referral award) or 'y' (Anniversary benefit) - No policy link to facts

## Cautions
- Do not assume section requirements based on names alone
- Verify each section against explicit policy rules
- Avoid adding sections for false attributes
- The policy may have exceptions not covered in the reference material

Current observations and environment feedback always override this skill.