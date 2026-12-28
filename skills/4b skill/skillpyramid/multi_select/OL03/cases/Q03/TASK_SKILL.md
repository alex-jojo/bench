# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on company policy and fact-driven decisions, prioritizing catalog entries aligned with equipment issuance and relocation context.

## Possible Strategies
1. Check the company_equipment status to determine if equipment handover is required.
2. Evaluate cross_city_move and support_requested flags to determine if relocation support is needed.
3. Use reference material to validate section requirements against the work order's facts.

## Retrieved Lessons
- **Equipment handover (d)** is required when company_equipment is true.
- **Onboarding contact (b)** is implied by the need to coordinate a welcome letter for a new employee.
- **Relocation support (e)** is required if support_requested is true, but not if it's false and cross_city_move is false.

## Execution Checklist
- **company_equipment**: True → Add **d (Equipment handover)**.
- **cross_city_move**: False → No relocation support needed.
- **support_requested**: False → No relocation support needed.
- **normally_remote**: False → No remote access needed.
- **cohort_training**: False → No training schedule needed.

## Cautions
- Policy may require sections beyond explicit fact matches; always prioritize reference material over direct fact correlations.
- Ensure no extra or duplicate sections are added.
- Submit only when all required sections are included exactly once.