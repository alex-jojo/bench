# Source Posting Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Transform a base worksheet into the required format of delivering one original posting per row with its period, store, source account, and signed amount.

## Possible Strategies
1. Expand store, period, and account groups to materialize grouping keys.
2. Use the preloaded dictionary to index accounts.
3. Map lines to assign reporting lines, ensuring the output matches the target format.
4. Validate that `source_rows` is present before publishing.

## Retrieved Lessons
- **sequential-group-expansion-mapping**: Expand store → period → account groups to generate required outputs.
- **dependency-r10-r05**: Validate that `mapped_rows` aligns with the target deliverable.
- **dependency-r10-r08**: Expanding groups is critical for generating `source_rows`.

## Execution Checklist
1. **Expand store group** (`expand_store`) to materialize `store_expanded`.
2. **Expand period group** (`expand_period`) to materialize `period_expanded`.
3. **Expand account group** (`expand_account`) to materialize `account_expanded`.
4. **Check available outputs**: Confirm `store_expanded`, `period_expanded`, and `account_expanded` are present.
5. **Index accounts** (`index_accounts`) using `dictionary_attached` from starting stock.
6. **Map lines** (`map_lines`) to assign reporting lines, generating `mapped_rows`.
7. **Validate output**: Ensure `source_rows` is present in `available_outputs` (if not, recheck grouping steps).
8. **Publish** (`publish`) when all required outputs (e.g., `store_expanded`, `mapped_rows`) are confirmed.

## Cautions
- **Single-use operations**: Avoid reapplying tools like `expand_store` after they’ve been used.
- **Field alignment**: Ensure `map_lines` does not replace `source_rows` with `mapped_rows` unless explicitly required.
- **Resource limits**: Stay within `work_units` (3) and `release_candidates` (1).
- **Order dependency**: Group expansions must follow `store → period → account` for proper context.
- **Publication validation**: Only publish when `source_rows` and other required outputs are explicitly present.

Current observations and environment feedback always override this skill.