# Onboarding Section Selection for Cross-City Relocation with Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city relocation, support requests, and cohort training requirements.

## Possible Strategies
1. Add mandatory appointment (a) through policy rule reuse
2. Add onboarding contact (b) for cross-city moves with support requests
3. Add training schedule (c) when cohort training is required
4. Add relocation support (e) for cross-city moves with support requests

## Retrieved Lessons
- Mandatory appointment (a) is always required for onboarding workflows
- Onboarding contact (b) is required when cross_city_move = true and support_requested = true
- Training schedule (c) is required when cohort_training = true
- Relocation support (e) is required when cross_city_move = true and support_requested = true

## Execution Checklist
1. Add section "a" (Appointment) - Mandatory for all onboarding workflows
2. Add section "b" (Onboarding contact) - Required for cross-city moves with support requests
3. Add section "c" (Training schedule) - Required for cohort training
4. Add section "e" (Relocation support) - Required for cross-city moves with support requests

## Cautions
- Do not add sections x (Referral award) or y (Anniversary benefit) without explicit policy justification
- Ensure no duplicate sections are added
- Verify all sections align with the five facts in the work order

Current observations and environment feedback always override this skill.