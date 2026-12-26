# Plan Door Positions from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `door_positions` in model coordinates and publish the door-position deliverable. Do not build a full model when the order requests only the door-position table.

## Possible Strategies
Work backward from the acceptance artifact. If `door_positions` is already confirmed, publish without further processing. Otherwise, choose the shortest supported route from the confirmed stock, count submission as a call, and omit operations whose outputs are already available. Resume from intermediate stock only when it matches the conditions of a demonstrated step or the step’s prerequisites are independently established.

## Retrieved Lessons
The R01 door-position order was accepted from `source_sheets` and `east_metric` after west calibration, stitching, axis extraction, intersection splitting, endpoint welding, and door resolution. R08 independently produced `door_positions` before building any wall footprints, wall solids, or cut openings. Neither route needed `metric_mosaic`. The longer R03, R05, and R09 wall and model routes show that resolving doors after extrusion works, not that extrusion is required. Use the same-deliverable route rather than replaying work done for a different acceptance target.

## Execution Checklist
1. Confirm the order’s acceptance artifact, inventory, and budget. The supplied source-only order starts with `source_sheets`, 12 work units, and 14 calls; `publish` is the designated submission tool.
2. For source-only stock, use `calibrate_east_sheet` to obtain `east_metric` and reach the R01 starting inventory. This is an inferred bridge from the available source sheets and the east-fragment tool, not a step executed in R01. Follow the demonstrated continuation from that stock, checking each output before advancing:
   - `calibrate_west_sheet` → `west_metric`
   - `stitch_sheets` → `assembled_plan`
   - `extract_wall_axes` → `wall_axes`
   - `split_intersections` → `split_axes`
   - `weld_endpoints` → `wall_network`
   - `resolve_door_positions` → `door_positions`
3. Before each call, confirm that the proposed output is absent, the established inputs or demonstrated stock are present, and enough resources remain. From source-only stock, this plan takes seven work units and eight calls including submission, without inspection. This is the supported route cost, not proof that every step is indispensable.
4. Execute one action at a time. Replace the confirmed inventory with any `available_outputs` list in the receipt; do not merge it with older lists. If an expected output is not confirmed, reassess rather than advancing or retrying blindly. Use `inspect` only if an inventory or resource uncertainty affects the next decision.
5. Once `door_positions` is confirmed and the order has no other acceptance requirements, call `publish` and check the acceptance receipt. Submission ends the order.

## Cautions
A successful sequence establishes sufficient stock, not a minimal dependency graph. Do not infer shortcuts such as stitching raw sheets or resolving doors before the wall network solely from tool descriptions. Do not add mosaic calibration, wall construction, opening cuts, or floor work to the supported door-only route.

Repeating completed processing or processing with a missing input permanently voids the candidate. Every attempt costs a call; applied processing costs one work unit, and processing with zero work units has no effect. Inspection and publication cost no work units but do cost calls. An `invalid_action_format` receipt executes nothing; if the order remains open, choose the next single action from the last confirmed inventory.

Current observations and environment feedback always override this skill.