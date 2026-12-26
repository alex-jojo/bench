# Ledger Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for grouped output materialization, focusing on period-store-reporting line deliverables through prerequisite-dependent tool sequences.

## Possible Strategies
1. Expand period groups to expose required hierarchical structure.
2. Attach account dictionaries to enable line mapping.
3. Map source rows to reporting lines using the dictionary.
4. Aggregate totals by period/store/reporting line.
5. Publish final worksheet once deliverables are validated.

## Retrieved Lessons
- **structured-tool-sequence-for-output-materialization**: Emphasizes sequential tool application with dependency checks.
- **grouped-tool-application-for-output-materialization**: Highlights grouping expansion and aggregation as core steps.
- **dependency-r12-r07**: Confirms that store_expanded is pre-available, eliminating redundant store expansions.
- **dependency-r12-r06**: Validates that dictionary attachment precedes mapping.

## Execution Checklist
1. **Check for period_expanded**: If missing, execute `expand_period` to expose period grouping.
2. **Attach dictionary**: Run `load_dictionary` to prepare for line mapping.
3. **Map lines**: Use `map_lines` to assign reporting lines to source rows (assumed present in base worksheet).
4. **Aggregate totals**: Apply `aggregate` to generate store_totals using mapped rows and period/store keys.
5. **Publish**: Submit worksheet when store_totals meet deliverable criteria.

## Cautions
- **Prerequisite order**: `load_dictionary` must precede `map_lines`; missing `source_rows` voids mapping.
- **Work unit efficiency**: Minimize redundant expansions (e.g., store_expanded is pre-available).
- **Validation**: Confirm `store_totals` matches period-store-reporting line grouping before publishing.
- **Failure handling**: If `source_rows` is missing (contradicting base worksheet assumptions), the task cannot complete.

Current observations and environment feedback always override this skill.