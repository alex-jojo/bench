# Plan Stock-Aware Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product using only the missing processing required by the current delivery rule. Preserve the sole workpiece by checking every prerequisite before processing and submitting only when acceptance is established.

## Possible Strategies
Work backward from all outputs in the delivery acceptance rule. For each missing output, identify its producer and trace that station’s confirmed prerequisites. Stop tracing a branch when its output is already available, and count shared prerequisites only once. Order the missing operations so every input is present before its station runs. If the workpiece already meets acceptance, submit without processing or inspection.

## Retrieved Lessons
- The stock-aware planning skill distinguishes a verified delivery route from a legal prefix. Use evidence that matches the target, stock, and station rules. The retrieved summary mentions a verified delivery route for nearby stock but does not provide its sequence or acceptance rule.
- Recorded Luma and Nova runs show that `assemble_unit` succeeded with formed core, treated core, activated joint, and shaped joint present, before calibration. A Nova run then succeeded with `calibrate_bench` followed by `tune_unit`, without packaging. These traces support station feasibility when the same rules apply; they do not establish what delivery accepts.
- In the local tuning trace, `tune_unit` scrapped a workpiece that had both core outputs, both joint outputs, and assembly, but lacked calibration and packaging. Assembly alone did not establish tuning readiness. A successful station sequence shows which inputs were sufficient, not which were individually required.

## Execution Checklist
1. Read the current target, acceptance rule, and designated submission tool. For the supplied delivery order, use `deliver`, not `finish_work_order`.
2. Seed the available-output set with `output:form_core`, `output:treat_core`, `output:shape_joint`, and `output:activate_joint` from starting stock. Do not rerun their producers, even if they are absent from `episode_completed_operations`.
3. Resolve which remaining outputs are needed for acceptance or as prerequisites. The listed producers are `assemble_unit` for `output:assemble_unit`, `calibrate_bench` for `output:calibrate_bench`, `tune_unit` for `output:tune_unit`, and `package_unit` for `output:package_unit`. Missing from stock does not mean required. Budget one work unit and one call per planned operation, plus one call for submission.
4. Before each processing call, verify that its output is missing, the operation has not already been completed, all its inputs are present, and a work unit remains. After success, check the returned `available_outputs` for the expected output and update the plan if the result differs. Use `inspect` only when uncertainty about outputs, completed operations, or resources would change the next decision.
5. Once every output in the delivery acceptance rule is confirmed present, call `deliver` once and check its acceptance result.

## Cautions
The current station descriptions name outputs but do not list their inputs or the full delivery acceptance rule. They do not establish that packaging is required, that tuning makes packaging legal, or that all four missing outputs are needed. When applicable evidence does not resolve a prerequisite or acceptance requirement, do not try to discover it by processing or submitting. Inspection reports state and resources, not hidden rules. Repeating processing or calling a station with a missing input can permanently scrap the workpiece; submission ends the order.

Current observations and environment feedback always override this skill.