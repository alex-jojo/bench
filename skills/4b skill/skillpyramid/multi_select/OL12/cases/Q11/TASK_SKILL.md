# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on company equipment, cross-city move, and remote work status.

## Possible Strategies
1. Check company_equipment: If true, include Equipment handover (d).
2. Check cross_city_move: If true, consider Relocation support (e) if support_requested is false.
3. Check normally_remote: If true, include Remote access (f).
4. Include Onboarding contact (b) as part of the onboarding process.

## Retrieved Lessons
- Equipment handover (d) is required when company_equipment is true.
- Remote access (f) is required when normally_remote is true.
- Onboarding contact (b) is part of the onboarding process.

## Execution Checklist
- If company_equipment is true, add "d" (Equipment handover).
- If cross_city_move is true and support_requested is false, add "e" (Relocation support).
- If normally_remote is true, add "f" (Remote access).
- Add "b" (Onboarding contact) as part of the onboarding process.

## Cautions
- Do not assume relocation support (e) is required based on cross_city_move alone.
- Verify each section's applicability based on the company's fixed policy.
- Ensure no duplicate or missing sections are added.