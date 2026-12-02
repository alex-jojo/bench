# Reporting Line Assignment with Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the account dictionary and store expansion, preserving year-end adjustment entries.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize `store_expanded` if missing.
2. **Map Lines**: Apply `map_lines` to assign reporting lines using `dictionary_attached` and `store_expanded`.
3. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated.

## Retrieved Lessons
- **Dictionary and Expansion Mapping**: `load_dictionary` and `expand_store` are prerequisites for `map_lines` (dependency-r05-r05).
- **Group Expansion Workflow**: Expand required groups (store) before publication (group-expansion-and-publication-pattern).

## Execution Checklist
1. **Check Store Expansion**: If `store_expanded` is missing, call `expand_store` (1 call, 1 work unit).
2. **Verify Dictionary**: Confirm `dictionary_attached` is present (already in starting_stock).
3. **Apply Mapping**: Use `map_lines` to assign reporting lines (1 call, 1 work unit).
4. **Publish**: Submit worksheet via `publish` once `mapped_rows` is generated (1 call, 1 work unit).

## Cautions
- **Work Unit Limits**: Ensure no more than 3 work units are consumed (expand_store + map_lines + publish).
- **Batch Preservation**: Avoid aggregating year-end adjustments; rely on `base_worksheet` for original postings.
- **Missing Outputs**: If `source_rows` are missing, verify they are part of `base_worksheet` before proceeding.

Current observations and environment feedback always override this skill.