# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Always include "Appointment" (a) for onboarding workflows.
2. Include "Equipment handover" (d) when company_equipment is true.
3. Evaluate "Relocation support" (e) based on cross_city_move and support_requested.
4. Avoid unnecessary sections like "Remote access" (f) if the employee is already remote.

## Retrieved Lessons
- **Section "a" (Appointment)** is always required for onboarding workflows (confirmed by reward in step 1).
- **Section "d" (Equipment handover)** is required when company_equipment is true (confirmed by reward in step 3).
- **Section "e" (Relocation support)** is excluded when cross_city_move is true but support_requested is false (evidence rules it out in this case).
- **Section "f" (Remote access)** is not required when the employee is already working remotely (normally_remote = true).

## Execution Checklist
1. **Add "a" (Appointment)** - Always required for onboarding.
2. **Add "d" (Equipment handover)** - Required because company_equipment is true.
3. **Avoid adding "e" (Relocation support)** - Not required as support_requested is false despite cross_city_move being true.
4. **Avoid adding "f" (Remote access)** - Not required as the employee is already remote.

## Cautions
- Do not assume requirements based on section names.
- Cross-city move may require relocation support even without explicit request.
- Company equipment always requires equipment handover.

Current observations and environment feedback always override this skill.