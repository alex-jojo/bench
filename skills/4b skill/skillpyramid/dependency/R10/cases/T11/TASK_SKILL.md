# Source Posting Processor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Transform the base worksheet into a deliverable containing original postings with period, store, source account, and signed amount.

## Possible Strategies
1. **Expand Groups**: Use `expand_store` to materialize the store group (already present in starting stock).
2. **Load Dictionary**: Attach the account dictionary to enable account indexing.
3. **Index Data**: Use `index_accounts` to map source accounts to supplier records.
4. **Map Lines**: Assign reporting lines to original postings using `map_lines`.
5. **Publish**: Submit the worksheet when `source_rows` and required outputs are present.

## Retrieved Lessons
- **deliverable-materialization-pattern**: Follow the sequence of expanding groups, indexing, mapping, and publishing.
- **dependency-r10-r01**: `expand_store` directly produces `store_expanded`, which is already available, so no further expansion is needed.

## Execution Checklist
1. **Check Prerequisites**: Ensure `base_worksheet` and `store_expanded` are present (already in starting stock).
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
3. **Index Accounts**: Apply `index_accounts` to build the batch index.
4. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings.
5. **Verify Outputs**: Confirm `mapped_rows` and `source_rows` are generated.
6. **Publish**: Submit the worksheet using `publish` when all deliverables are met.

## Cautions
- **Irreversible Actions**: Avoid applying `expand_period` or `aggregate` unless necessary, as they may void the candidate.
- **Prerequisite Checks**: Ensure `load_dictionary` is used before `index_accounts` and `map_lines`.
- **Work Unit Limits**: Use resources efficiently to avoid exceeding work unit limits.
- **Publication Condition**: Only publish when `source_rows` and required outputs are confirmed.