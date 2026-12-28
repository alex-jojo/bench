# Ledger Close: Source Posting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To map original postings to include period, store, source account, and signed amount details, ensuring the worksheet meets the deliverable criteria for publication.

## Possible Strategies
1. **Expand Period and Store Groups**: Ensure period and store groups are expanded to access their data.
2. **Load Account Dictionary**: Attach the account dictionary to link source accounts to supplier records.
3. **Index Accounts**: Build an account index to facilitate mapping.
4. **Map Lines**: Assign reporting lines to original postings to generate the required output.
5. **Publish**: Submit the worksheet once the required output is achieved.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Apply the `map_lines` tool to generate `mapped_rows` after necessary prerequisites.
- **dependency-r11-r08**: Expand account, store, and period groups in sequence followed by publication.
- **dependency-r11-r05**: Index accounts, expand period, and map lines to produce `mapped_rows` for publication.

## Execution Checklist
1. **Check Work Units**: Ensure sufficient work units (2) are available for operations.
2. **Expand Period**: Use `expand_period` to generate `period_expanded` (required for mapping).
3. **Expand Store**: Use `expand_store` to generate `store_expanded` (required for mapping).
4. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
5. **Index Accounts**: Use `index_accounts` to build `account_index`.
6. **Map Lines**: Use `map_lines` to assign reporting lines, producing `mapped_rows`.
7. **Validate Output**: Confirm `mapped_rows` contains period, store, account, and amount details.
8. **Publish**: Use `publish` to submit the worksheet once `mapped_rows` is available.

## Cautions
- **Single-Use Processing**: Apply each tool only once; reapplying voids the candidate.
- **Prerequisite Checks**: Ensure all required outputs (e.g., `period_expanded`, `store_expanded`) are available before proceeding.
- **Work Unit Constraints**: Limit operations to the available work units (2) to avoid resource exhaustion.
- **Publication Trigger**: Publication is only valid when `mapped_rows` is explicitly generated and meets the deliverable criteria.

Current observations and environment feedback always override this skill.