# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Evaluate the `cross_city_move` flag to determine if relocation support is needed
2. Check the `support_requested` status to confirm relocation support requirements
3. Verify other relevant attributes that might affect section requirements

## Retrieved Lessons
- Relocation support (section e) is required only when `support_requested = true` regardless of other factors like `cross_city_move`

## Execution Checklist
- Check if `support_requested` is true (current value: false)
- Verify if `cross_city_move` is true (current value: true)
- Confirm if any other attributes require additional sections
- Add section **e** only if `support_requested = true`
- Submit when all required sections are added

## Cautions
- Do not assume section requirements based on attribute names
- Policy may require sections based on combinations of facts not immediately obvious from names
- The `cross_city_move` flag alone does not trigger any section requirements

Current observations and environment feedback always override this skill.