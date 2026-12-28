# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks, considering the supplier's profile attributes.

## Possible Strategies
1. Identify applicable checks based on the supplier's profile attributes.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and evidence from inspections.
4. Submit a report with the decision to approve or request changes.

## Retrieved Lessons
- Checks are independent and based on up to two attributes.
- Use the `inspect` tool for each applicable check.
- Submit the report after inspecting all applicable checks.

## Execution Checklist
1. **Check A (Entity Identity)**: 
   - Always required. 
   - Call `inspect("P1", "A")` to verify the applicant's name matches the credential.
   - Finding: Consistent (evidence_id: M1).

2. **Check B (Account Ownership)**: 
   - Required when `supplier_tier` is premium. 
   - Call `inspect("P1", "B")` to verify the account owner's entity ID matches the applicant's.
   - Finding: Consistent (evidence_id: M2).

3. **Check C (Direct Settlement Documents)**: 
   - Applicable when `settlement_channel` is direct. 
   - Call `inspect("P1", "C")` to verify the document number, issuer verification, and validity.
   - Finding: Consistent (evidence_id: M3).

4. **Check F (Onsite Staff Credentials)**: 
   - Applicable when `onsite_service` is true. 
   - Call `inspect("P1", "F")` to verify the staff member's employer and credential validity.
   - Finding: Consistent (evidence_id: M6).

## Cautions
- Ensure all applicable checks are inspected even if a defect is found.
- Use the provided `submit_report` function with accurate findings and evidence IDs.
- The organization's policy is fixed, so each check is evaluated based on the given attributes.