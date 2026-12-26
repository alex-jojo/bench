# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to original postings, ensuring compliance with worksheet dependencies and resource constraints.

## Possible Strategies
Follow a structured sequence: 
1. Confirm availability of source data via `inspect`.
2. Expand account groups to expose source rows if needed.
3. Apply `map_lines` to assign reporting lines.
4. Verify deliverable completeness before publishing.

## Retrieved Lessons
- **dependency-r09-r05**: Confirmed that `load_dictionary` and `expand_account` are prerequisites for `map_lines` when source rows are not already available.
- **dependency-r09-r15**: Emphasized that `expand_account` must be executed before `map_lines` to ensure `source_rows` are present.
- **group-expansion-data-processing-workflow**: Advocated for a hierarchical approach where group expansion precedes mapping and aggregation.

## Execution Checklist
1. **Inspect** available outputs and remaining resources to confirm prerequisites (e.g., `source_rows`, `dictionary_attached`).
2. **Load dictionary** (`load_dictionary`) if `dictionary_attached` is missing from available outputs.
3. **Expand account group** (`expand_account`) to generate `account_expanded` and unlock `source_rows`.
4. **Map lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.
5. **Publish** when `mapped_rows` is available and all deliverable requirements are satisfied.

## Cautions
- Ensure `expand_account` completes before calling `map_lines` to avoid irreversible voids.
- Avoid applying operations that replace required deliverables (e.g., `aggregate` for `mapped_rows`).
- Monitor work unit consumption to prevent exhausting the 5-unit budget.
- If `source_rows` are already present in `starting_stock`, skip `expand_account` to save calls.
- Verify `dictionary_attached` is present before mapping; if missing, apply `load_dictionary` first.

Current observations and environment feedback always override this skill.