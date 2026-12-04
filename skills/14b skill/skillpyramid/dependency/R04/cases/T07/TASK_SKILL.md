# Map Source Postings with Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver original postings with reporting lines assigned to each source account by generating `mapped_rows` through prerequisite steps.

## Possible Strategies
1. Expand period group to unlock source_rows
2. Build account index and attach dictionary
3. Map lines to assign reporting lines
4. Verify deliverable completeness and publish

## Retrieved Lessons
- Use expand-group-for-output-materialization to generate required group expansions when deliverables explicitly target them
- Follow dependency-r04-r20's sequence for group expansion, mapping, and aggregation when needed
- Use dependency-r04-r06's indexing and mapping workflow for reporting-line assignment

## Execution Checklist
1. **Verify source_rows availability**:
   - If missing, apply `expand_period` to generate `period_expanded` (costs 1 call/work unit)
   - This unlocks source_rows from the worksheet

2. **Ensure account_index exists**:
   - If missing, apply `index_accounts` (costs 1 call/work unit)

3. **Attach account dictionary**:
   - Apply `load_dictionary` to produce `dictionary_attached` (costs 1 call/work unit)

4. **Map lines to assign reporting lines**:
   - Apply `map_lines` to generate `mapped_rows` (costs 1 call/work unit)

5. **Verify deliverable completeness**:
   - Confirm `mapped_rows` is in `available_outputs`
   - Ensure no unmet dependencies exist

6. **Publish deliverable**:
   - Apply `publish` when all requirements are met (costs 1 call, 0 work units)

## Cautions
- Avoid redundant expansions: Only expand groups when required by missing outputs
- Verify work_units before executing mapping: Ensure at least 4 work units available for prerequisite steps
- Do not assume source_rows availability: Always check through inspection before mapping
- If period_expanded is missing but source_rows are available, skip expand_period
- Publication will fail if dictionary mappings are incomplete or source_rows are missing

Current observations and environment feedback always override this skill.