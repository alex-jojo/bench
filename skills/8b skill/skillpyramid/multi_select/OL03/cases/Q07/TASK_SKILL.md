# Onboarding Section Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city move attributes

## Possible Strategies
1. Always include mandatory appointment section 'a'
2. Add onboarding contact section 'b' for cross-city moves
3. Check for additional requirements based on other flags

## Retrieved Lessons
- Mandatory appointment section 'a' is always required (from onboarding-section-selector)
- Onboarding contact section 'b' is required for cross_city_move=true (from onboarding-section-selector)
- Relocation support section 'e' is only required when support_requested=true (from multi-select-ol03-r18)
- Anniversary benefit section 'y' is conditionally added for specific scenarios (from multi-select-ol03-r04)

## Execution Checklist
- Add section 'a' (Appointment) - always required
- Add section 'b' (Onboarding contact) - required for cross_city_move=true
- Do not add section 'e' (Relocation support) - support_requested=false
- Do not add section 'x' (Referral award) or 'y' (Anniversary benefit) - conditions not met
- Verify no duplicate sections are added
- Submit when all required sections are added

## Cautions
- Do not assume section requirements based on names alone
- Follow exact policy conditions for section inclusion
- Mandatory 'a' section must always be included
- Avoid adding sections not explicitly mandated by policy

Current observations and environment feedback always override this skill.