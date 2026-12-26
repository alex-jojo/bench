# Structured Data Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals by aggregating data grouped by period, store, and reporting line from structured financial worksheets, while respecting resource constraints.

## Possible Strategies
1. Expand necessary groups to expose source_rows
2. Map source_rows to reporting lines using account_index
3. Aggregate mapped data by period/store/reporting line
4. Publish when store_totals is complete

## Retrieved Lessons
- From dependency-r12-r07: If pre-expanded groups are present, avoid redundant expansions. In this case, account_expanded is missing but account_index is present, suggesting expansions may not be needed for mapping.
- From dependency-r12-r05: When source_rows are exposed via period expansion, the sequence load_dictionary → expand_period → map_lines → publish achieves the deliverable with minimal calls.
- From structured-data-processing-workflow: Ensure prerequisite validation before applying operations to avoid voiding the candidate.

## Execution Checklist
1. **Check for source_rows**: If missing, expand period group using `expand_period` (consumes 1 work unit and 1 call)
2. **Map lines**: Apply `map_lines` using source_rows and account_index (requires source_rows, consumes 1 work unit and 1 call)
3. **Aggregate results**: Execute `aggregate` to compute totals by period, store, and reporting line (requires mapped_rows, consumes 1 work unit and 1 call)
4. **Publish**: Confirm store_totals is available and submit using `publish` (consumes 0 work units and 1 call)

## Cautions
- Work units are limited (5 available) - prioritize essential operations
- Expansions must be done in correct hierarchical order if multiple groups need expanding
- Aggregation requires mapped_rows as prerequisite
- Cannot reuse supplier-provided outputs if already consumed
- If `map_lines` fails, inspect available_outputs to confirm source_rows and account_index are present

Current observations and environment feedback always override this skill.