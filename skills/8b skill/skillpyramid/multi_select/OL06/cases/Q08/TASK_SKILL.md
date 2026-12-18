# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections when relocation support is requested, following company policy dependencies.

## Possible Strategies
1. Check support_requested flag first as it directly triggers relocation support
2. Verify cross_city_move and company_equipment flags for additional dependencies
3. Ensure no sections are added beyond policy requirements

## Retrieved Lessons
- When support_requested is true, relocation support (e) is required regardless of cross_city_move status
- Company_equipment and cohort_training flags do not trigger sections when support is requested
- Never add sections based on flag names alone; follow explicit policy rules

## Execution Checklist
- Check draft for existing sections
- If support_requested is true and no relocation support (e) is present:
  - Add_section("e")
- Always include Appointment (a) and Onboarding contact (b) as mandatory sections
- Always include Referral award (x) as a default benefit
- Submit when all required sections are added with no duplicates

## Cautions
- Do not add equipment (d) or training (c) sections when support is requested
- Verify policy rules override flag names for section requirements
- Submit only when exact sections are added with no duplicates

Current observations and environment feedback always override this skill.