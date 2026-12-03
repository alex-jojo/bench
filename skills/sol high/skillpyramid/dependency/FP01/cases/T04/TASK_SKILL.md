# Deliver FP01 Walls With Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and publish `walls_with_openings` without repeating drawing preparation or building unrelated floor geometry.

## Possible Strategies
Plan backward from the acceptance artifact. Cutting the scheduled openings uses `wall_solids` and `door_positions`. The verified wall geometry route builds `wall_footprints` from the supplied network and then extrudes them into `wall_solids`. Reuse any of these outputs already confirmed in inventory.

When stock contains `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network`, it matches the checkpoint reached in the successful R14 wall-only run. Its remaining route takes four processing calls and one publication call, using four work units. No preliminary inspection is needed when starting stock and resources are already confirmed.

## Retrieved Lessons
- R14 reached the matching checkpoint and then produced footprints, solids, door positions, and cut walls before publication was accepted. R03 corroborates that processing sequence from the same checkpoint. Neither route needed `metric_mosaic` or `room_boundaries` for the wall result.
- R05 demonstrated the same continuation with `room_boundaries` also present. That extra artifact is not a reason to trace rooms: R14 provides the closer match without it.
- R08 resolved door positions from the matching wall-network inventory before footprints or solids existed. Extrusion before door resolution is the tested R14 order, not a prerequisite for the resolver.
- R19 stopped at the wall network, which is reusable geometry, not an acceptance artifact. R03 and R08 also show why publication must follow the requirements of the specific order: a complete model needs more than either finished branch alone.

## Execution Checklist
1. Confirm that the order requests `walls_with_openings`, note any additional explicit acceptance artifacts, and initialize the confirmed inventory from `starting_stock`. Check that remaining calls cover every missing processing step plus publication, and that work units cover the processing.
2. From the matching checkpoint, choose one action at a time in the verified order below. Before each call, confirm the applicable inventory context and check that the named output is absent. If an output is already confirmed, skip its producer.
   - `build_wall_footprints` → `wall_footprints`, from the matching stock containing `wall_network`.
   - `extrude_walls` → `wall_solids`, after `wall_footprints` is confirmed.
   - `resolve_door_positions` → `door_positions`, with the matching drawing, calibrated fragments, and wall-network stock still confirmed.
   - `cut_openings` → `walls_with_openings`, once both `wall_solids` and `door_positions` are confirmed.
3. After each call, verify the expected output before relying on it. When a receipt includes `available_outputs`, replace the prior inventory with that list. If readiness cannot be determined from confirmed information, use `inspect` only to recover needed inventory or resource information.
4. Call `publish` only when `walls_with_openings` and every other explicitly required acceptance artifact are confirmed. Verify that the terminal receipt reports acceptance.

## Cautions
- Do not repeat processing for stocked outputs. Repeating completed processing or acting with a missing input voids the only candidate. With zero work units, processing has no effect.
- Do not add mosaic calibration, room tracing, or slab construction to the matched wall-only route. For different stock, establish prerequisites from applicable evidence rather than assuming the same route works or inferring exact inputs from tool descriptions.
- An `invalid_action_format` receipt costs one call and executes nothing. If the order remains open, choose the next single action from the last confirmed inventory. Publication is terminal; never use it to test readiness.

Current observations and environment feedback always override this skill.