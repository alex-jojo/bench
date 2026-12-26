# Produce Formed Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prerequisites are required, using minimal processing steps.

## Possible Strategies
1. Execute `form_core` directly as the sole required processing step since no prerequisites are documented in starting_stock
2. Verify through inspection that no hidden prerequisites exist
3. Submit the completed output using `finish_work_order`

## Retrieved Lessons
- **dependency-w02-r02**: Confirms direct execution of `form_core` when `treat_core` is available, but this case lacks `treat_core` in starting_stock
- **sequential-prerequisite-validation**: Ensures no hidden dependencies exist through inspection
- **dependency-w02-r13**: Validates that `form_core` can proceed without assembly prerequisites

## Execution Checklist
- [ ] Confirm starting_stock has no prior operations (already verified in initial observation)
- [ ] Execute `form_core` to produce required output
- [ ] Inspect available_outputs to confirm formed core availability
- [ ] Submit via `finish_work_order` when target output is achieved

## Cautions
- Assumes no hidden prerequisites; verify starting_stock state through inspection
- Direct execution may fail if undocumented prerequisites exist
- Ensure work_units are sufficient (24 available)
- Submission via `finish_work_order` is required for acceptance

Current observations and environment feedback always override this skill.