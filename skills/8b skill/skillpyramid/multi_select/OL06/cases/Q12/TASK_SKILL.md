# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as foundational steps
2. Add section c (Training schedule) when cohort_training is true
3. Add section d (Equipment handover) when company_equipment or cross_city_move is true
4. Add section e (Relocation support) when support_requested or cross_city_move is true
5. Add section f (Remote access) when normally_remote is true
6. Always include section x (Referral award) as a standard benefit

## Retrieved Lessons
- **Always required sections**: a (Appointment), b (Onboarding contact), x (Referral award)
- **Conditional sections**: 
  - c (Training schedule) requires cohort_training = true
  - d (Equipment handover) requires company_equipment = true OR cross_city_move = true
  - e (Relocation support) requires support_requested = true OR cross_city_move = true
  - f (Remote access) requires normally_remote = true
- **Never required**: y (Anniversary benefit) without explicit policy justification

## Execution Checklist
1. **Add section a** - Always required
2. **Add section b** - Always required
3. **Check cohort_training**: If true, **add section c**
4. **Check company_equipment or cross_city_move**: If true, **add section d**
5. **Check support_requested or cross_city_move**: If true, **add section e**
6. **Check normally_remote**: If true, **add section f**
7. **Add section x** - Always required
8. **Submit** when all required sections are added

## Cautions
- Verify each section's requirement independently against policy rules
- Avoid adding sections x or y without clear policy justification
- Follow the exact conditions from the merged policy rules
- The policy may require sections differently than attribute names suggest

Current observations and environment feedback always override this skill.