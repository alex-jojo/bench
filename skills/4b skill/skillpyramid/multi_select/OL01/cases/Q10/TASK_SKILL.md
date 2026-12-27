# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee facts and company policy.

## Possible Strategies
1. Check each catalog entry against the provided facts
2. Apply company policy rules for section applicability
3. Ensure each section is added exactly once

## Retrieved Lessons
- Onboarding requirements depend on cohort training, cross-city moves, and support requests
- Relocation support is required for cross-city moves and requested support
- Training schedule is required for cohort training
- Onboarding contact is a standard requirement

## Execution Checklist
- [ ] Check if cohort training is true → add "c:Training schedule"
- [ ] Check if cross-city move is true and support requested → add "e:Relocation support"
- [ ] Check if company equipment is true → add "d:Equipment handover"
- [ ] Check if normally remote is true → add "f:Remote access"
- [ ] Verify no duplicate sections
- [ ] Ensure all required sections are added exactly once

## Cautions
- Do not assume section requirements based on option names
- Verify company policy for section applicability
- Ensure sections are added in any order
- Only add sections that match the provided facts
- Avoid adding sections that are not required by the policy