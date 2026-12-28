# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the application's attributes.

## Possible Strategies
1. Evaluate each check (A-F) against the supplier's attributes to determine applicability.
2. Inspect applicable checks to determine findings.
3. Submit a report with findings and decision (approve or request_changes).

## Retrieved Lessons
- Check A applies when `data_access` is "anonymous".
- Check C applies when `settlement_channel` is "direct".
- Check E applies when `data_access` is "personal".
- Check F applies when `onsite_service` is "true".
- Check B and D are not applicable in this case.
- Check E is not applicable here due to "anonymous" data access.

## Execution Checklist
1. **Check A (Entity Identity)**:
   - Applicable: `data_access` is "anonymous".
   - Inspect: Compare applicant's name with credential name.
   - Finding: "subject_identity_mismatch" if names do not match.

2. **Check C (Direct Settlement Documents)**:
   - Applicable: `settlement_channel` is "direct".
   - Inspect: Verify document number, issuer verification, and validity.
   - Finding: "consistent" if all criteria are met.

3. **Check E (Data Processing Terms)**:
   - Not applicable: `data_access` is "anonymous".

4. **Check F (Onsite Staff Credentials)**:
   - Not applicable: `onsite_service` is "false".

## Cautions
- Always verify checks based on the correct attributes.
- Ensure all applicable checks are included in the report.
- If any check is defective, use "request_changes"; otherwise, "approve".
- Uninspected checks (e.g., B, D, E) are not included unless evidence confirms applicability.