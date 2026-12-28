# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings for applicable checks. Determine if the application meets the required criteria based on the provided attributes.

## Possible Strategies
1. Evaluate each check against the supplier's profile attributes (settlement_channel, settlement_region, data_access, onsite_service, supplier_tier).
2. Use the `inspect` tool to verify each applicable check.
3. Compile findings and submit a report with `submit_report`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable when `data_access` is "personal" (applies here).
- **Check B (Account Ownership)**: Always applicable (applies here).
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct" (applies here).
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "personal" (applies here).
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel is "direct").
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is "false").

## Execution Checklist
1. **Check A**: Inspect entity identity. Findings: consistent (evidence ID: V3).
2. **Check B**: Inspect account ownership. Findings: consistent (evidence ID: V2).
3. **Check C**: Inspect direct settlement documents. Findings: consistent (evidence ID: V4).
4. **Check E**: Inspect data processing terms. Findings: consistent (evidence ID: V1).

## Cautions
- Ensure checks are only performed if they match the profile attributes.
- Do not assume checks are applicable based on names alone.
- Complete all applicable checks even if defects are found.