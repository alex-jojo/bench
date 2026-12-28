# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application using predefined checks (A-F) based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Map supplier attributes to applicable checks using the supplier-check-applicability-rules.
2. Inspect each applicable check in any order.
3. Compile findings and submit a report with decision.

## Retrieved Lessons
- Always require Check A (Entity identity)
- Require Check D (Platform payment authorization) when settlement_channel is platform
- Require Check E (Data processing terms) when data_access is not none
- Require Check F (Onsite staff credentials) when onsite_service is true

## Execution Checklist
1. Inspect Check A (Entity identity) using application_id=P1
2. Inspect Check D (Platform payment authorization) using application_id=P1
3. Inspect Check E (Data processing terms) using application_id=P1
4. Inspect Check F (Onsite staff credentials) using application_id=P1
5. Submit report with findings from all inspected checks

## Cautions
- Complete all applicable checks even if defects are found
- Use the correct application_id (P1) for all inspect calls
- Ensure checks are applied based on attribute combinations
- Verify that no check is applied when it should not be
- Preserve policy requirements for check applicability

Current observations and environment feedback always override this skill.