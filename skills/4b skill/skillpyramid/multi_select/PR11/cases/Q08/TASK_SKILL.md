# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application and submit a report with findings and evidence, ensuring all applicable checks are evaluated based on the application's attributes.

## Possible Strategies
1. Map supplier attributes to applicable checks using the provided rules.
2. Inspect each applicable check to determine its finding and evidence ID.
3. Compile findings into a report and submit it with the appropriate decision.

## Retrieved Lessons
- Check A (Entity identity) is always required.
- Check D (Platform payment authorization) is required when settlement_channel is platform.
- Check E (Data processing terms) is required when data_access is not none.
- Check B, C, and F are not required based on the current attributes.

## Execution Checklist
1. Inspect Check A (Entity identity) to verify applicant's name matches the credential.
2. Inspect Check D (Platform payment authorization) to validate platform payment authorization details.
3. Inspect Check E (Data processing terms) to confirm data processing terms are present.

## Cautions
- Ensure all applicable checks are inspected even if a defect is found.
- Use the provided evidence IDs from inspect calls in the report.
- Submit the report only after all applicable checks are completed.

Current observations and environment feedback always override this skill.