# Source Posting Processor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the base worksheet to deliver original postings with period, store, source account, and signed amount metadata by expanding necessary groups, loading dictionaries, and mapping lines.

## Possible Strategies
1. Expand account and period groups to materialize required keys.
2. Load the account dictionary to establish mappings.
3. Map lines to assign reporting lines and metadata.
4. Publish when the worksheet meets the deliverable criteria.

## Retrieved Lessons
- **Account Expansion**: `expand_account` is required to generate `account_expanded` for publication (dependency-r09-r18).
- **Period Expansion**: `expand_period` produces `period_expanded`, essential for the target (dependency-r09-r02).
- **Mapping Lines**: `map_lines` directly generates `mapped_rows` with required metadata (dependency-r09-r06).

## Execution Checklist
1. **Check for Missing Expansions**: Ensure `account_expanded` and `period_expanded` are available. If not, apply `expand_account` and `expand_period`.
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
3. **Map Lines**: Apply `map_lines` to assign reporting lines and metadata to original postings.
4. **Publish**: Submit the worksheet via `publish` when `source_rows` contain period, store, source account, and signed amount per row.

## Cautions
- Avoid redundant expansions; only perform necessary steps to meet the target.
- Limited work units require efficient use of tools (e.g., skip unnecessary aggregations).
- If `account_expanded` is missing, publication will fail unless expanded.
- Verify that `map_lines` correctly assigns metadata to ensure `source_rows` meet the target format.

Current observations and environment feedback always override this skill.