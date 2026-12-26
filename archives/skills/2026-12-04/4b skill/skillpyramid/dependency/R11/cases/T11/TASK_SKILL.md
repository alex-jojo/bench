# Source Posting Mapping and Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate deliverables that require mapping original postings to include period, store, source account, and signed amount metadata, then publish the worksheet to meet the target output.

## Possible Strategies
1. Validate the worksheet state to ensure required metadata (period, store, account) is available.
2. Apply `map_lines` to assign reporting lines to original postings, generating `mapped_rows` with the required metadata.
3. Confirm that `mapped_rows` now contain the necessary fields (period, store, account, signed amount).
4. Submit the worksheet for publication once the deliverable criteria are met.

## Retrieved Lessons
- **Group Expansion and Publication**: Ensure all necessary group expansions (account, store, period) are performed before publication. However, in this case, `account_expanded` is already available, and `period_expanded`/`store_expanded` may not be required if metadata is pre-existing.
- **Line Mapping Validation**: Use `map_lines` to assign reporting lines to original postings, which directly populates the required metadata fields.
- **Output Structure Alignment**: Ensure `mapped_rows` are validated to include all required fields before publication.

## Execution Checklist
1. **Inspect Worksheet State**: Confirm that the base worksheet contains the original postings and that `account_expanded` is available.
2. **Apply `map_lines`**: Use the `map_lines` tool to assign reporting lines to original postings, which will populate the period, store, account, and signed amount fields.
3. **Validate Metadata**: Ensure `mapped_rows` now include all required metadata fields (period, store, account, signed amount).
4. **Publish Worksheet**: Submit the worksheet for publication once the deliverable criteria are met, ensuring `source_rows` (or `mapped_rows`) are present and valid.

## Cautions
- Avoid reapplying operations already performed by the supplier or during this order, as it voids the candidate and ends the order.
- Ensure `map_lines` is used only when source_rows metadata is incomplete.
- If `period_expanded` or `store_expanded` are required, expand them first (using `expand_period`/`expand_store`), but this may exceed available work units. If metadata is already present in the worksheet, skip expansion.
- Publication is only valid when the required output (`source_rows` or `mapped_rows`) is present and no conflicting operations have invalidated the worksheet.

Current observations and environment feedback always override this skill.