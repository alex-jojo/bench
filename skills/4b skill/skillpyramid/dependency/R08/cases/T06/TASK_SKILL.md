# Hierarchical Aggregation for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate data into store totals per period and reporting line using mapping and aggregation tools, ensuring compliance with the task's deliverable requirements.

## Possible Strategies
1. **Expand Account and Store Groups**: Apply `expand_account` and `expand_store` to materialize `account_expanded` and `store_expanded` (required for downstream processing).
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary if `dictionary_attached` is missing.
3. **Map Lines**: Apply `map_lines` to assign reporting lines and generate `mapped_rows`.
4. **Aggregate Data**: Use `aggregate` to produce `store_totals` based on the expanded groups and mapped lines.
5. **Publish**: Submit the worksheet for publication once all prerequisites are satisfied.

## Retrieved Lessons
- **Hierarchical Group Expansion**: Follow the sequence `expand_account` → `expand_store` to ensure correct grouping for aggregation (from `hierarchical-group-expansion-and-processing-for-publication`).
- **Mapping and Aggregation**: Use `map_lines` to generate `mapped_rows` before `aggregate` to produce `store_totals` (from `group-expansion-sequence-for-publication`).

## Execution Checklist
1. **Check Group Expansions**: Ensure `account_expanded` and `store_expanded` are present. If missing, apply `expand_account` and `expand_store`.
2. **Load Dictionary**: If `dictionary_attached` is missing, use `load_dictionary` to attach the account dictionary.
3. **Map Lines**: Apply `map_lines` to assign reporting lines and generate `mapped_rows`.
4. **Aggregate Data**: Use `aggregate` to produce `store_totals` based on the expanded groups and mapped lines.
5. **Validate Outputs**: Confirm `store_totals` is generated and meets the task's criteria.
6. **Publish**: Submit the worksheet using `publish` once all required outputs are validated.

## Cautions
- **Group Order**: Apply `expand_account` before `expand_store` to avoid candidate voiding.
- **Single-Use Processing**: Reapplying tools like `expand_account` or `aggregate` voids the candidate; ensure each step is performed once.
- **Required Outputs**: Ensure `store_totals` is explicitly validated before publication, as missing intermediate outputs (e.g., `source_rows`) can cause publication failure.
- **Work Units**: Monitor remaining work units to avoid exceeding limits during expansion and aggregation steps.

Current observations and environment feedback always override this skill.