# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks, considering the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Evaluate each check (A-F) against the five attributes.
2. Apply checks that depend on at most two attributes.
3. Submit findings and a decision (approve or request_changes) based on the results.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applicable when `data_access` is "anonymous" (from multi-select-pr10-r05).
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel` is "platform" (from multi-select-pr10-r10).
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is "true" (from multi-select-pr10-r05).

## Execution Checklist
1. **Check A**: Inspect if `data_access` is "anonymous".
2. **Check D**: Inspect if `settlement_channel` is "platform".
3. **Check F**: Inspect if `onsite_service` is "true".
4. Submit report with findings and decision.

## Cautions
- Ensure checks are based on the five attributes only.
- Do not assume missing data.
- Complete all applicable checks even if a defect is found.

Current observations and environment feedback always override this skill.