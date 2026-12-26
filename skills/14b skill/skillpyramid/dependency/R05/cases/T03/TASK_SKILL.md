# Reporting Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings through dictionary-attached mapping when worksheet groups are expanded

## Possible Strategies
1. Load account dictionary to enable mapping
2. Expand store group to generate source_rows
3. Map lines using dictionary and source data
4. Confirm mapped_rows output is available

## Retrieved Lessons
- **group-expansion-key-materialization**: Expanding worksheet groups is essential for generating source data required for mapping operations
- **dependency-r05-r05**: `map_lines` requires both dictionary attachment and source_rows availability
- **dependency-r05-r08**: Store expansion directly generates source_rows needed for mapping
- **dependency-r05-r20**: Store expansion is prerequisite for source_rows generation

## Execution Checklist
1. Check if `dictionary_attached` exists in available_outputs
   - If missing: Apply `load_dictionary` (costs 1 call, 1 work unit)
2. Confirm `source_rows` is available
   - If missing: Apply `expand_store` (costs 1 call, 1 work unit)
3. Apply `map_lines` to assign reporting lines (costs 1 call, 1 work unit)
4. Verify `mapped_rows` appears in available_outputs
5. When worksheet meets deliverable requirements, apply `publish`

## Cautions
- Dictionary attachment is prerequisite for successful mapping
- Store expansion consumes work units and calls
- Mapping requires both dictionary and source data to be available
- Publication should only occur when mapped_rows matches required_output
- Avoid applying aggregate or other operations that would consume remaining work units unnecessarily

Current observations and environment feedback always override this skill.