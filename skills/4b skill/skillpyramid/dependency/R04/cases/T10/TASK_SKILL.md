# Ledger Close Publication Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate group expansions, line mapping, and aggregation to generate store_totals for publication, ensuring compliance with deliverable requirements.

## Possible Strategies
1. **Expand Groups**: Apply store → account → period expansions in sequence to generate required expanded outputs.
2. **Map Lines**: Assign reporting lines using the loaded dictionary.
3. **Aggregate Totals**: Use aggregation to produce store_totals.
4. **Publish**: Submit the worksheet for delivery once all required outputs are materialized.

## Retrieved Lessons
- **Group Expansion Order**: Store, account, and period expansions must follow a specific sequence to enable dependent outputs (group-expansion-for-publication).
- **Mapping Dependency**: Mapping requires the dictionary to be attached (publication-pipeline-coordination).
- **Resource Efficiency**: Prioritize essential expansions to minimize work unit consumption (publication-preparation-framework).

## Execution Checklist
1. **Expand Store**: Use `expand_store` to generate `store_expanded` (required for period and account expansions).
2. **Expand Account**: Apply `expand_account` to create `account_expanded` (needed for line mapping).
3. **Expand Period**: Execute `expand_period` to produce `period_expanded` (critical for deliverable validation).
4. **Map Lines**: Call `map_lines` to assign reporting lines using the attached dictionary (`dictionary_attached`).
5. **Aggregate Totals**: Use `aggregate` to generate `store_totals` (required output for publication).
6. **Publish**: Submit the worksheet via `publish` when `store_totals` is present and all prerequisites are met.

## Cautions
- **Work Unit Constraints**: Limited work units (5) require prioritizing essential expansions; avoid redundant operations.
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are present before mapping.
- **Order Sensitivity**: Store → account → period expansion sequence is critical for dependent outputs; deviations may void the candidate.
- **Publication Validation**: Verify `store_totals` is present in available_outputs before publishing to prevent rejection.

Current observations and environment feedback always override this skill.