# Generate Mapped Rows from Account Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `mapped_rows` output by expanding the account group, leveraging existing `account_index`, and mapping original postings to reporting lines while preserving year-end adjustment entries.

## Possible Strategies
1. Expand the account group to unlock mapping prerequisites.
2. Use pre-existing `account_index` and `dictionary_attached` to map postings.
3. Apply `map_lines` to assign reporting lines and ensure signed amounts are preserved.

## Retrieved Lessons
- **dependency-r03-r17**: Use `expand_account` and `map_lines` directly since `account_index` is already available.
- **expand-account**: Account expansion is mandatory to unlock mapping workflows.
- **dependency-r03-r10**: Mapping requires prior account expansion, but indexing is already satisfied via starting_stock.

## Execution Checklist
- **Confirm** `account_expanded` is missing (initially_missing_outputs includes it).
- **Apply** `expand_account` to generate `account_expanded` (1 call, 1 work unit).
- **Verify** `account_expanded` appears in `available_outputs`.
- **Apply** `map_lines` to produce `mapped_rows` (1 call, 1 work unit).
- **Check** `mapped_rows` is present in `available_outputs` and matches delivery requirements.
- **Publish** `mapped_rows` using `publish` (1 call, 0 work units).

## Cautions
- Account expansion is single-use; reapplying voids the candidate.
- Preserve signed amounts by avoiding aggregation or unintended data merging.
- Ensure `account_expanded` is not already present before invoking `expand_account`.
- Resource limits restrict steps: 3 work units and 5 calls remain.

Current observations and environment feedback always override this skill.