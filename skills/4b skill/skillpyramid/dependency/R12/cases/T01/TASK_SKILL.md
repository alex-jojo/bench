# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the account index linking source account codes to supplier record keys using the base worksheet.

## Possible Strategies
1. Apply the `index_accounts` tool to create the required `account_index` output.
2. Verify the output is generated and meets deliverable criteria.
3. Publish the worksheet once the output is confirmed.

## Retrieved Lessons
- **grouped-tool-application-for-output-materialization**: Use sequential tool application to resolve grouping constraints and generate deliverables.
- **structured-tool-sequence-for-output-materialization**: Apply tools in a defined sequence to ensure dependencies are met.

## Execution Checklist
1. **Check Availability**: Confirm the `base_worksheet` is available and `account_index` is missing.
2. **Apply Tool**: Execute `index_accounts` to produce `account_index`.
3. **Verify Output**: Ensure `account_index` is present in the worksheet.
4. **Publish**: Submit the worksheet for delivery using `publish` once the output is confirmed.

## Cautions
- Ensure the `base_worksheet` is available and no prior `account_index` exists.
- Limited work units (2) restrict parallel operations; prioritize minimal steps.
- Applying `index_accounts` after `account_index` is already present voids the candidate.
- Follow the exact sequence to avoid voiding the candidate due to missing prerequisites.