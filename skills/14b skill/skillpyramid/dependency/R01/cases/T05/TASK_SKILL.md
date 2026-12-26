# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process structured worksheet data to deliver original postings with reporting lines assigned to each source account, using minimal calls and work units.

## Possible Strategies
Follow the standardized workflow: 
1. Expand account groups to unlock source rows
2. Attach account dictionary for mapping
3. Map source rows to reporting lines
4. Publish when mapped_rows is achieved

## Retrieved Lessons
- **dependency-r01-r05**: Mapping requires account expansion first to unlock source_rows
- **dependency-r01-r08**: Account expansion is prerequisite for accessing source data
- **work-order-processing-abstract**: Prioritize required outputs while conserving work units

## Execution Checklist
1. Confirm account_expanded is missing from available_outputs
2. Execute `expand_account` to generate account_expanded and source_rows
3. Verify dictionary_attached is missing
4. Execute `load_dictionary` to attach account mapping definitions
5. Execute `map_lines` to produce mapped_rows
6. Confirm mapped_rows appears in available_outputs
7. Execute `publish` to submit deliverable

## Cautions
- Never execute map_lines without first expanding account group
- Verify work_units ≥ 3 before starting (expansion, dictionary load, mapping)
- Do not reprocess already completed outputs
- Publication requires exact mapped_rows output matching deliverable

Current observations and environment feedback always override this skill.