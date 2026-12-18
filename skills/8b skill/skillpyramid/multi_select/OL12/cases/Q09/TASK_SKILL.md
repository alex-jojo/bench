# Onboarding Section Selection for Cross-City Relocation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city relocation and support request based on company policy.

## Possible Strategies
1. Verify cross_city_move and support_requested flags
2. Check catalog entries for dependencies on these facts
3. Select required sections based on policy

## Retrieved Lessons
- For cross-city moves with relocation support, appointment (a) is mandatory per policy
- Relocation support (e) is required when support is requested
- Mandatory appointment (a) applies to all relocation scenarios
- Onboarding contact (b) is required for cross-city moves with support requests

## Execution Checklist
- Check cross_city_move flag (true)
- Check support_requested flag (true)
- Add section a (Appointment)
- Add section b (Onboarding contact)
- Add section e (Relocation support)
- Submit when all required sections are added

## Cautions
- Policy may require sections even if their names don't directly match facts
- Always verify flags before adding sections
- No other sections are required based on given facts

Current observations and environment feedback always override this skill.