# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application attributes to determine which checks (A-F) apply, inspect them, and submit findings with evidence IDs for review.

## Possible Strategies
1. Map checks to attributes using the supplier-check-applicability-rules framework.
2. Inspect all applicable checks regardless of initial findings.
3. Submit findings with "approve" or "request_changes" based on consistency.

## Retrieved Lessons
- Check A (Entity identity) is always required.
- Check C (Direct settlement documents) applies when settlement_channel is direct.
- Check E (Data processing terms) applies when data_access is not "none".
- Check B, D, F apply based on tier, channel, and onsite_service attributes.

## Execution Checklist
1. **Check A**: Inspect entity identity (applicant name vs. credential) using material_handle M1.
2. **Check C**: Validate direct settlement documents (document number, issuer verification, validity) using material_handle M3.
3. **Check E**: Confirm data processing terms (purpose limitations, access controls, deletion terms) using material_handle M5.

## Cautions
- Always inspect all applicable checks even if defects are found.
- Use the current application_id "P1" for all inspect and submit_report calls.
- Ensure findings match the evidence_id from the inspection results.
- If any check returns "defective", use "request_changes"; otherwise, "approve".

Current observations and environment feedback always override this skill.