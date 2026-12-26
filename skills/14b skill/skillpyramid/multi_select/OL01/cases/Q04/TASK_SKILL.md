# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Use employee facts to determine required catalog entries by checking each section against policy rules that link facts to sections. Always include mandatory sections and evaluate conditional sections based on the five defined attributes.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides framework for mapping employee attributes to required sections. Always include section a (Appointment) for all new hires. Include section c (Training schedule) if cohort_training is true. Include section d (Equipment handover) if company_equipment is true.
- **multi-select-ol01-r18**: Demonstrates fact-based section selection methodology. Confirms that equipment handover (d) is required when company_equipment is true, and training schedule (c) is required when cohort_training is true.
- **multi-select-ol01-r01**: Shows how to handle onboarding-related attributes. Confirms that appointment (a) is always required.

## Execution Checklist
1. **Always include** section a (Appointment) for all new hires
2. **Include** section c (Training schedule) if `cohort_training` is true
3. **Include** section d (Equipment handover) if `company_equipment` is true
4. **Exclude** sections e (Relocation support), f (Remote access), x (Referral award), and y (Anniversary benefit) as their triggering conditions are not met in this case
5. Submit when all required sections are selected

## Cautions
- Do not assume section requirements based solely on section names
- Follow policy rules strictly even if they contradict intuitive expectations
- Treat x and y as policy-driven inclusions only when explicitly justified by company-wide policy

Current observations and environment feedback always override this skill.