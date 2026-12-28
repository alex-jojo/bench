# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on applicable checks. Determine which checks apply based on the five public attributes and inspect them to find defects.

## Possible Strategies
1. Evaluate each check against its relevant attributes (up to two) to determine applicability.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with the correct decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applies when `data_access` is `none` (from multi-select-pr07-r07). The applicant's name matches the credential (consistent).
- **Check B (Account Ownership)**: Not applicable (supplier_tier is `standard` but `onsite_service` is `true`).
- **Check C (Direct Settlement Documents)**: Not applicable (settlement_channel is `platform`).
- **Check D (Platform Payment Authorization)**: Not applicable (data_access is `none`).
- **Check E (Data Processing Terms)**: Not applicable (data_access is `none`).
- **Check F (Onsite Staff Credentials)**: Not applicable (data_access is `none`).

## Execution Checklist
1. **Check A**: Inspect using `inspect("P1", "A")` to verify entity identity. The applicant's name matches the credential (consistent).
2. **Other Checks**: None are applicable based on current attributes.

## Cautions
- Attribute combinations may vary; always verify against current application data.
- If any check finds a defect, use `request_changes`. Otherwise, approve.
- Ensure all applicable checks are inspected even if defects are found.