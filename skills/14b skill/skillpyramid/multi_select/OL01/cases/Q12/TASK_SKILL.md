# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Map employee facts to catalog entries using explicit policy rules, checking each section independently against fact combinations.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides general framework for mapping facts to sections
- **multi-select-ol01-r18**: Focuses on section selection based on onboarding facts (e.g., d, e, f are required when company_equipment, support_requested, and normally_remote are true respectively)

## Execution Checklist
1. **Always include** section `a` (Appointment) for all new hires
2. **Include** section `c` (Training schedule) if `cohort_training` is true
3. **Include** section `f` (Remote access) if `normally_remote` is true
4. **Include** section `d` (Equipment handover) if `company_equipment` is true
5. **Include** section `e` (Relocation support) if both `support_requested` and `cross_city_move` are true
6. **Exclude** sections `x` (Referral award) and `y` (Anniversary benefit) unless explicitly required by company-wide policy (not directly tied to specific attributes)
7. **Exclude** sections not explicitly required by the above rules

## Cautions
- Do not assume section requirements based solely on section names
- Follow policy rules strictly even if they contradict intuitive expectations
- Treat `x` and `y` as policy-driven inclusions rather than attribute-dependent

Current observations and environment feedback always override this skill.