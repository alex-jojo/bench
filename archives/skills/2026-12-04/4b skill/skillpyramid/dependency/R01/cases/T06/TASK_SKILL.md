# Ledger Close Aggregate Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) by expanding store groups, mapping reporting lines, and applying aggregation, ensuring compliance with the "Store close schedule" work order requirements.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize store-level data.
2. **Attach Dictionary**: Apply `load_dictionary` to enable accurate mapping of reporting lines.
3. **Map Lines**: Use `map_lines` to assign reporting lines to source postings.
4. **Aggregate Totals**: Apply `aggregate` to compute store-level totals.
5. **Publish**: Submit the finalized worksheet for delivery.

## Retrieved Lessons
- **Publication Workflow Preparation**: Ensure expanded groups (`store_expanded`) and attached dictionaries are present before publication.
- **Resource Management**: Prioritize essential operations (e.g., `expand_store`, `load_dictionary`) to minimize work unit consumption.
- **Reporting Line Mapping**: Use `map_lines` after dictionary attachment to ensure accurate line assignments.

## Execution Checklist
1. **Expand Store Group**:
   - Apply `expand_store` to generate `store_expanded` (required for aggregation).
   - Confirm `store_expanded` appears in `available_outputs`.

2. **Attach Dictionary**:
   - Use `load_dictionary` to attach the account dictionary.
   - Verify `dictionary_attached` is present in `available_outputs`.

3. **Map Reporting Lines**:
   - Execute `map_lines` to assign reporting lines to source postings.
   - Ensure `mapped_rows` is generated and available.

4. **Aggregate Totals**:
   - Apply `aggregate` to produce `store_totals` using the mapped data.
   - Validate `store_totals` is present in `available_outputs`.

5. **Publish**:
   - Use `publish` to submit the worksheet once `store_totals` are confirmed.
   - Confirm publication is accepted and the worksheet meets deliverable criteria.

## Cautions
- **Work Unit Efficiency**: Limit redundant operations (e.g., avoid re-expanding already expanded groups).
- **Prerequisite Checks**: Ensure `dictionary_attached` is present before `map_lines` and `aggregate`.
- **Order Dependency**: `expand_store` must precede `load_dictionary` and `map_lines` to unlock store-level data.
- **Environment Feedback**: Adjust steps if `store_expanded` or `dictionary_attached` are missing, but avoid irreversible operations (e.g., `publish` without `store_totals`).

Current observations and environment feedback always override this skill.