# Map Source Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process hierarchical worksheet data to deliver `mapped_rows` by expanding nested groups and mapping original postings to reporting lines.

## Possible Strategies
1. Expand store group to unlock `source_rows` (prerequisite for mapping)
2. Apply `map_lines` to assign reporting lines to postings
3. Submit worksheet when `mapped_rows` is complete

## Retrieved Lessons
- From dependency-r06-r05: Expanding store groups is critical to expose `source_rows` required for mapping operations
- From dependency-r06-r08: Sequential expansion of hierarchical groups can directly reveal `source_rows` without intermediate mapping steps
- From structured-hierarchical-data-processing: Group expansion must precede mapping operations when source data is nested

## Execution Checklist
1. Verify `source_rows` is missing from available outputs
2. Apply `expand_store` to unlock nested postings data
3. Confirm `source_rows` is now available in worksheet
4. Execute `map_lines` to assign reporting lines to postings
5. Validate `mapped_rows` appears in available outputs
6. Use `publish` to submit completed worksheet

## Cautions
- Expanding groups consumes work units - verify resource availability before operations
- Mapping operations require explicit `source_rows` availability
- Publication requires exactly `mapped_rows` to be present in outputs
- Avoid redundant expansions of account/period groups if store expansion alone suffices

Current observations and environment feedback always override this skill.