# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using standardized checks based on attribute dependencies and policy constraints.

## Possible Strategies
1. Perform mandatory entity verification checks (A and B)
2. Inspect checks based on attribute combinations:
   - Check C if settlement_channel is direct
   - Check E if data_access is personal
   - Check F if onsite_service is true
3. Submit report with findings and decision

## Retrieved Lessons
- Entity verification (A/B) is always required
- Check C applies to direct settlements
- Check E applies to personal data access
- Check F applies to onsite services
- All checks must be inspected before submission

## Execution Checklist
1. Inspect Check A (Entity identity) - Required for all applications
2. Inspect Check B (Account ownership) - Required for all applications
3. Inspect Check C (Direct settlement documents) - Required when settlement_channel is direct
4. Inspect Check E (Data processing terms) - Required when data_access is personal
5. Verify all findings are consistent
6. Submit report with all applicable checks and findings

## Cautions
- Entity verification checks must be completed first
- Attribute combinations determine check applicability
- Defective material requires request_changes but other checks must still be completed
- Always use the current application ID (P1) for inspections

Current observations and environment feedback always override this skill.