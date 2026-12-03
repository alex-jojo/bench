# Plan FP01 Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and publish `floor_slabs` for every enclosed room without repeating single-use processing or building unrelated wall artifacts.

## Possible Strategies
Work backward from the acceptance artifact, `floor_slabs`. If it is missing, identify the verified route through `room_boundaries` and match the confirmed inventory to the latest applicable point on that route. Reuse artifacts already present instead of rerunning their producers. If `floor_slabs` is already confirmed for the floor-only order, proceed directly to publication.

## Retrieved Lessons
- **Plan from acceptance, not tool order.** A supplied artifact means its producer already ran, even if that producer is absent from the current episode’s completion history.
- **Reuse the verified suffix.** In R20, after welding, the inventory contained `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network`. This matches the supplied stock for the current order. From that state, room tracing and slab construction succeeded, followed by accepted publication. R12 corroborates the same suffix from an earlier starting point.
- **Keep floor and wall acceptance separate.** A wall network is useful input, not a floor deliverable. Completed wall solids or door positions do not substitute for slabs. The verified floor route needed neither `metric_mosaic` nor wall footprints, wall solids, door positions, or opening cuts.

## Execution Checklist
1. Use `starting_stock` as the initial confirmed inventory. Verify that `floor_slabs` is the required artifact and `publish` is the specified submission tool. The supplied stock matches R20’s post-weld state, so the remaining route takes **three calls and two work units**, including publication. No initial `inspect` is needed.
2. With that inventory confirmed, `room_boundaries` absent, and enough resources for the remaining route, call `trace_rooms`. Confirm `room_boundaries` in the receipt.
3. With `room_boundaries` and the verified route state confirmed, `floor_slabs` absent, and at least one work unit and two calls remaining, call `build_floor_slabs`. Confirm `floor_slabs` in the receipt.
4. Once the confirmed inventory contains `floor_slabs`, call `publish` and verify that publication was accepted. Do not use publication to test readiness; it ends the order.
5. Send one action per call. Whenever a receipt includes `available_outputs`, replace the tracked inventory with that complete list. An `invalid_action_format` receipt consumes one call but executes no action. If the order remains open, reassess the budget and choose the next single action from the last confirmed inventory. Use `inspect` only if missing state or resource information prevents a safe decision.

## Cautions
The verified route establishes that the recorded inventory is sufficient, not the exact minimum inputs of each operation. If the inventory differs, match another verified route state or establish the prerequisites independently; do not guess from tool names. Repeating completed processing or acting with missing inputs permanently voids the only candidate. Processing has no effect at zero work units. Reserve one call for publication and one work unit per remaining processing step.

Current observations and environment feedback always override this skill.