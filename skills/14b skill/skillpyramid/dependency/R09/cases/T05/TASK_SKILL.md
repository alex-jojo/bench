# Reporting-line Mapping with Prerequisite Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Reporting-line Mapping with Prerequisite Expansion. Deliver the original postings with a reporting line assigned to each source account by materializing required group keys and applying dependent operations.

## Possible Strategies
1. Expand the account group to unlock source_rows (prerequisite for mapping).
2. Index accounts to create batch linkage (if not in starting_stock).
3. Load the account dictionary to enable reporting-line resolution.
4. Map lines to assign reporting lines to source postings.
5. Publish when mapped_rows is achieved.

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Use `expand_account` to materialize the account group as a prerequisite for downstream operations requiring `source_rows`.
- **dependency-r09-r06**: Follow the sequence `index_accounts` → `load_dictionary` → `map_lines` → `publish` when account indexing and dictionary attachment are prerequisites for mapping.
- **dependency-r09-r08**: Confirm that `expand_account` is required to generate `source_rows` when they are not present in starting_stock.

## Execution Checklist
1. **Check for missing prerequisites**: Use `inspect` to confirm `account_expanded` and `source_rows` are not already in `available_outputs`.
2. **Expand account group**: Apply `expand_account` to generate `account_expanded`, which unlocks `source_rows`.
3. **Index accounts**: If `account_index` is missing, apply `index_accounts` to link source accounts to supplier records.
4. **Load dictionary**: Apply `load_dictionary` to attach the account dictionary to the workbook.
5. **Map lines**: Apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows`.
6. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is available.

## Cautions
- Avoid reusing operations already performed by the supplier (e.g., if `account_expanded` or `source_rows` are in starting_stock).
- Ensure `source_rows` is available before applying `map_lines` (missing `source_rows` will void the candidate).
- Monitor work units to prevent exhausting resources before completing the mapping sequence.
- If `account_index` is in starting_stock, skip `index_accounts` to conserve calls.

Current observations and environment feedback always override this skill.