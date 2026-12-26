

## Prerequisite Validation
Before any processing step, use inspect to verify: (1) required inputs are in available_outputs, (2) starting_stock contains pre-existing outputs, and (3) episode_completed_operations confirms prior steps. Never execute a tool without explicit input confirmation.

## Acceptance Rule Compliance
For deliver/finish_work_order, inspect must confirm 100% completion of all outputs in the target's acceptance rule. Partial completion results in permanent workpiece scrapping.

## Resource Optimization
Always check starting_stock first to avoid redundant processing. If required outputs exist in starting_stock, skip unnecessary steps to conserve work units and calls.

## Output Dependency Mapping
Maintain a structured understanding of input-output relationships: tune_unit requires assemble_unit, package_unit needs assemble_unit + calibrate_bench, etc. Cross-check these dependencies against available_outputs before execution.
