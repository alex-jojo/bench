# Onboarding Letter Generation Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes such as cross-city move and relocation support requests.

## Possible Strategies
1. Identify required sections using the employee's attributes.
2. Use the `write_section` tool to include the correct sections with the reference data.
3. Submit the letter once all required sections are correctly included.

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a), contact info (section b).
- **Conditional sections**: Handover method/date (section d) when cross_city_move is true, relocation contact/deadline (section e) when support_requested is true.
- **Excluded sections**: Access slot (section f) when normally_remote is false.

## Execution Checklist
1. Check the work order's attributes: cross_city_move (true), support_requested (true), normally_remote (false).
2. Include section a (position/start_date) with values from the reference.
3. Include section b (contact info) with values from the reference.
4. Include section d (handover method/date) with values from the reference.
5. Include section e (relocation contact/deadline) with values from the reference.
6. Do not include section f (access slot) as normally_remote is false.
7. Call `submit()` after all required sections are correctly written.

## Cautions
- Ensure field values match the reference data.
- Avoid including sections not required by the policy.
- Verify that all required sections are included and correctly formatted.
- Submit the letter only after all sections are correctly written.