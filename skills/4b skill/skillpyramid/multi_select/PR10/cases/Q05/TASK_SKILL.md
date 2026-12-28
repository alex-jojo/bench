# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the applicable checks. Determine whether to approve or request changes based on findings.

## Possible Strategies
1. Evaluate each check (A-F) against the supplier's profile attributes to determine applicability.
2. Inspect applicable checks to determine findings.
3. Submit findings and decide on approval or request changes.

## Retrieved Lessons
- Check A (Entity Identity) is applicable when `data_access` is "personal" and `supplier_tier` is "premium".
- Check B (Account Ownership) is applicable when `supplier_tier` is "premium" and `onsite_service` is "true".
- Check C (Direct Settlement Documents) is applicable when `settlement_channel` is "direct".
- Check F (Onsite Staff Credentials) is applicable when `onsite_service` is "true" and `data_access` is "personal".

## Execution Checklist
1. **Check B (Account Ownership)**: 
   - Applicable because `supplier_tier` is "premium" and `onsite_service` is "true".
   - Inspect using `inspect("B")`.
   - Findings: Consistent (no defect).

2. **Check C (Direct Settlement Documents)**: 
   - Applicable because `settlement_channel` is "direct".
   - Inspect using `inspect("C")`.
   - Findings: Consistent (no defect).

## Cautions
- Only checks based on the two relevant attributes from the profile are considered.
- Ensure checks are evaluated against the correct attributes, not data that's not present in the profile.
- If any check is defective, continue inspecting other applicable checks and use `request_changes`.

Current observations and environment feedback always override this skill.