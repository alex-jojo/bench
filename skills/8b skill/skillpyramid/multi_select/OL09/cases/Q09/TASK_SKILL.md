# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city moves and relocation support requests.

## Possible Strategies
1. Use cross_city_move and support_requested flags to determine required sections
2. Add mandatory appointment section "a" via onboarding protocol
3. Include "e" (Relocation support) when support_requested is true
4. Add "x" (Referral award) and "y" (Anniversary benefit) for relocation support

## Retrieved Lessons
- From multi-select-ol09-r13: Add "x" and "y" when relocation support is requested
- From relocation-support-requirement: Add "e" when support_requested is true
- From multi-select-ol09-r18: Include "a" via onboarding protocol

## Execution Checklist
- Check if cross_city_move = true and support_requested = true
- Add section "a" (Appointment) through onboarding protocol
- Add section "e" (Relocation support) due to support_requested = true
- Add section "x" (Referral award) for relocation support
- Add section "y" (Anniversary benefit) for relocation support

## Cautions
- Ensure no duplicate sections are added
- Verify all sections are required based on policy
- Do not add sections not explicitly required by the policy

Current observations and environment feedback always override this skill.