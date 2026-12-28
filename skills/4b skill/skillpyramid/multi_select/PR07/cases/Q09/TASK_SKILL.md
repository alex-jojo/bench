# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application to determine applicable checks based on the five public attributes and submit a report with findings and decision.

## Possible Strategies
1. Evaluate each check (A-F) against the application's attributes to determine applicability.
2. Inspect applicable checks using the provided material_handles.
3. Compile findings and submit a report with decision based on findings.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable. Compare applicant's name with credential. Consistent if names match.
- **Check B (Account Ownership)**: Applicable when supplier_tier is "standard". Compare account owner's entity ID with applicant's. Consistent if IDs match.
- **Check D (Platform Payment Authorization)**: Applicable when settlement_channel is "platform". Verify authorizing entity and signature verification.
- **Check E (Data Processing Terms)**: Applicable when data_access is "personal". Ensure purpose limitations, access controls, and deletion terms are present.

## Execution Checklist
1. **Check A**: Inspect using material_handle "A" (M1). Findings: Consistent (applicant name matches credential).
2. **Check B**: Inspect using material_handle "B" (M2). Findings: Consistent (account owner entity ID matches applicant's).
3. **Check D**: Inspect using material_handle "D" (M4). Findings: Consistent (authorized entity matches, signature verified).
4. **Check E**: Inspect using material_handle "E" (M5). Findings: Consistent (purpose limitation, access control, deletion terms present).

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use the provided material_handles for inspections.
- The decision is "approve" if all checks are consistent; "request_changes" if any check is defective.