# Plan a Door-Position Table from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the scheduled door positions in model coordinates. The acceptance artifact is `door_positions`; the work order succeeds when `publish` accepts the table.

## Possible Strategies
Work backward from `door_positions`. If it is already confirmed and satisfies the order’s acceptance requirements, publish without processing. Otherwise, find a verified inventory state for its producer and skip any preparation whose outputs are already supplied. Reserve one call for publication.

## Retrieved Lessons
`plan-fp01-from-acceptance` recommends matching the full inventory at the point of execution, not replaying a route merely because it shares one artifact. In `dependency-fp01-r16`, door resolution succeeded with `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network` present. The current order supplies that exact inventory, so splitting and welding are already complete. R16 also verified that this stock did not need `metric_mosaic`, room boundaries, wall footprints, wall solids, slabs, or cut openings to produce and publish the table.

The wall and complete-model routes in `dependency-fp01-r03`, `dependency-fp01-r05`, and `dependency-fp01-r09` resolved doors after extrusion, but that order does not make extrusion a prerequisite. As `dependency-fp01-r19` illustrates, a confirmed wall network is an intermediate, not proof that the requested deliverable is ready.

## Execution Checklist
1. Read the required artifact, submission tool, and budgets from the order. Use `starting_stock` before the first action. Thereafter, whenever a receipt includes `available_outputs`, replace the confirmed inventory with that list rather than merging it with earlier stock.
2. If `door_positions` is missing and the confirmed inventory matches the seven-artifact R16 state above, check that at least one work unit and two calls remain. Call `resolve_door_positions` once. For a different inventory, proceed only if the resolver’s prerequisites are independently established or a verified route reaches a supported state.
3. Check the receipt for `door_positions`. Once it is confirmed and the order is still open, call `publish`. Verify acceptance in the publication receipt. With the supplied stock, this takes two calls and one work unit: one call to create the missing artifact and one to submit it.

## Cautions
- Never repeat a producer whose output is already stocked or whose processing is confirmed complete. Repetition or processing with a missing input permanently voids the candidate. With no work units left, processing cannot advance the order.
- The verified R16 state establishes sufficiency, not that every listed artifact is individually necessary. Do not infer prerequisites from tool descriptions, add mosaic calibration as a precaution, or use processing to test an uncertain dependency.
- Send one action at a time. Use `inspect` only when inventory or resources need clarification; it costs a call and does not establish unstated prerequisites. An `invalid_action_format` receipt costs a call but executes nothing. If the order remains open, reassess from the last confirmed inventory.
- Publication ends the order. Do not use it to probe readiness or substitute a related artifact for `door_positions`.

Current observations and environment feedback always override this skill.