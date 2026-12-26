# Form Core Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Core-output-manufacturing: Generate the `output:form_core` target when starting stock contains no prior processing.

## Possible Strategies
Directly execute the core-forming station (`form_core`) as the sole required operation, as confirmed by trajectory evidence where `form_core` was called after inspection revealed its absence in starting stock. Submission follows via `finish_work_order` once the output is available.

## Retrieved Lessons
- **dependency-w10-r02**: Confirms `form_core` must be executed once to generate the required output when starting stock contains no prior processing (e.g., only `output:treat_core` present). Success depends on direct execution without redundant steps.
- **manufacturing-workflow-sequential-processing**: Validates that single-step workflows are acceptable when no prerequisites exist, aligning with the observed trajectory.

## Execution Checklist
1. **Inspect** to confirm `output:form_core` is absent from starting stock (as noted in initial observation).
2. **Execute `form_core`** to generate the required output (consumes 1 work unit).
3. **Inspect again** to verify `output:form_core` is now available in `available_outputs`.
4. **Submit** using `finish_work_order` to complete the work order.

## Cautions
- Do not execute redundant operations like `treat_core` or `calibrate_bench` as they consume work units without contributing to the target output.
- Verify starting_stock status before proceeding to avoid unnecessary processing.
- Reusing completed operations (e.g., re-running `form_core`) will scrap the workpiece.

Current observations and environment feedback always override this skill.