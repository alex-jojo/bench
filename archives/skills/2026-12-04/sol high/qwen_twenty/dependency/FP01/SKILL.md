<trajectory_skill id="R01">
## FP01 — Reuse confirmed outputs for door-position orders

Treat `starting_stock` as the initial inventory and each receipt’s `available_outputs` as its complete replacement. Plan backward from the requested deliverable. Skip any processing whose output is already present, and run only missing steps with confirmed inputs. A repeat or missing-input attempt voids the candidate, so don’t use processing to probe dependencies. Send one action per call; an `invalid_action_format` receipt costs a call but changes no inventory. Publish only when all required artifacts are confirmed.

**Recorded route (R01, steps 1–7).** Starting with `east_metric` and `source_sheets`, the order successfully ran `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`. Each step added its named output. With `door_positions` confirmed, `publish` was accepted. The route used six work units and seven calls, with no inspection.

**What this establishes.** For R01’s stock and deliverable, neither `calibrate_mosaic` nor a `metric_mosaic` artifact was required: the artifact was absent when wall-axis extraction succeeded and remained absent in the last confirmed inventory before acceptance. The wall-solid, opening-cut, and room/floor branches were also unnecessary for this order. The successful sequence establishes sufficiency, not minimality or exact prerequisites: earlier outputs coexisted, so it does not show whether stitching needs both calibrated fragments, whether door resolution specifically needs `wall_network`, or whether mosaic calibration is needed with different stock.
</trajectory_skill>

<trajectory_skill id="R02">
# FP01 skill: Build room floors from partial calibration

Use `starting_stock` as the initial inventory and each receipt’s `available_outputs` as its complete replacement. Reuse listed outputs: repeating completed processing or acting with a missing input voids the candidate. Choose one action at a time, reserve a call for `publish`, and submit only once the required artifacts are confirmed.

**Verified route (R02, steps 1–8).** Starting with `source_sheets` and `west_metric`, run `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`. Step 7 confirmed `floor_slabs`; step 8 accepted `publish`. This route used seven work units and eight calls, with no inspection or west recalibration.

**Limits of the evidence.** R02 rules out `metric_mosaic` as a prerequisite for axis extraction or accepted room-floor publication **under these conditions**: it was absent from both relevant inventories. Wall footprints, wall solids, and opening artifacts were also absent at acceptance. The route is sufficient, not proven shortest: the trace does not show whether stitching could succeed without both fragment calibrations, which earlier artifacts the later tools actually require, or whether a mosaic-based route would also work. Acceptance with all intermediates present does not establish that `floor_slabs` alone would suffice in a different inventory.
</trajectory_skill>

<trajectory_skill id="R03">
# FP01: Reuse the supplied drawing and finish both branches

Treat `starting_stock` as the initial inventory and each receipt’s `available_outputs` as its complete replacement. Run only missing processing with confirmed inputs. Never rerun a producer for an output already in stock: duplicate processing or processing with missing inputs voids the candidate. An `invalid_action_format` receipt spends a call but executes nothing; if the order remains open, resume from the last confirmed inventory.

- **Verified wall route (R03, steps 1–5):** With `assembled_plan`, `east_metric`, `west_metric`, `source_sheets`, `wall_axes`, and `split_axes` supplied, `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` produced `walls_with_openings`. `metric_mosaic` was absent throughout, so it was not required for this wall route under the recorded conditions. The run does not isolate the exact inputs to door resolution, prove that extrusion must precede it, or establish when mosaic calibration might be needed with different stock.
- **Finish the floor branch before publishing a complete model (R03, step 6):** `publish` rejected the candidate and ended the order without voiding it. The last confirmed inventory had `walls_with_openings` but no `floor_slabs`, so walls alone were insufficient for the requested floors-and-walls deliverable. The tool descriptions suggest `trace_rooms` → `build_floor_slabs` for the missing floor work, but R03 did not test that branch, its prerequisites, or whether the two finished artifacts alone guarantee acceptance.

Use confirmed inventory to avoid unnecessary inspection, and reserve `publish` for when all required artifacts are present.
</trajectory_skill>

<trajectory_skill id="R04">
# FP01 — Complete the wall-opening model from confirmed stock

Use `starting_stock` as the initial inventory and replace it with each receipt’s `available_outputs` when present. Call one action at a time. Reuse existing outputs: repeating processing or running it without a required input voids the candidate. Avoid inspection when the inventory is already clear, and reserve `publish` for when all required artifacts are confirmed.

**What R04 establishes.** At step 1, `resolve_door_positions` produced `door_positions` from the supplied stock without `metric_mosaic`, `wall_solids`, or room outputs. At steps 2–3, `trace_rooms` and `build_floor_slabs` succeeded, but neither produced `walls_with_openings`. At step 4, `publish` was rejected and ended the order without voiding the candidate. The room and slab outputs were therefore not substitutes for the missing wall deliverable. The failed publication does not invalidate the successful processing steps.

**Provisional plan for equivalent stock.** Resolve door positions, extrude the supplied wall footprints, cut the openings using the wall solids and door positions, then publish once `walls_with_openings` is confirmed. This is a four-call candidate plan, not a demonstrated success: R04 never attempted extrusion or cutting, so their exact prerequisites and final acceptance were not tested. Likewise, tracing rooms after resolving doors does not establish that tracing requires door positions; the order may have been incidental.
</trajectory_skill>

<trajectory_skill id="R05">
# FP01 skill: Deliver walls with scheduled openings

Start from `starting_stock`; when a receipt includes `available_outputs`, use it as the complete current inventory. Reuse existing outputs and issue only one action at a time. Repeating completed processing or processing without a required input voids the candidate. Skip inspection when the inventory is already confirmed, and `publish` only once all required deliverables are present.

**Verified route (R05, steps 1–5).** Starting with `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries`, run `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`. Each processing receipt confirmed its named output. Publication was accepted after `walls_with_openings` appeared: five calls, four work units.

**What the evidence rules out.** R05 succeeded without `metric_mosaic` or `floor_slabs` ever appearing in the inventory, so neither was required under those conditions. That does not show they are unnecessary for other stocks or deliverables.

**What remains untested.** The sequence proves that resolving doors *after* extrusion works, not that extrusion must come first. The assembled plan, both fragment calibrations, and the existing wall and room geometry were all present together, so the run does not isolate which inputs each operation needs or establish the earlier calibration and stitching order. Use the verified route for matching conditions, not as a universal dependency graph or proof that no shorter route exists.
</trajectory_skill>

<trajectory_skill id="R06">
## FP01 — Plan from confirmed inventory

Treat `starting_stock` and each subsequent `available_outputs` list as the complete inventory. Reuse supplied and completed outputs. Run only missing processing with confirmed prerequisites: replaying a completed operation or running one without a required input voids the candidate. Count submission in the call budget, and use `publish` only once all acceptance artifacts are confirmed.

**Verified route (R06, steps 1–3):** Starting with `east_metric` and `source_sheets`, `calibrate_west_sheet` added `west_metric`, `stitch_sheets` added `assembled_plan`, and `extract_wall_axes` added `wall_axes`. None of those receipts listed `metric_mosaic`. This rules out needing mosaic calibration for stitching or axis extraction under those recorded conditions. It does not establish that both sheet calibrations are necessary, that another route is shorter, or that mosaic calibration is unnecessary with other starting stock.

**Room floors (R06, step 4):** `publish` at `wall_axes` was rejected and closed the order without voiding the candidate. The earlier processing succeeded, but the explicitly required `floor_slabs` was missing. The tool descriptions suggest `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` as a continuation, but R06 did not test that sequence, its exact prerequisites, or whether `floor_slabs` alone suffices for acceptance.
</trajectory_skill>

<trajectory_skill id="R07">
## FP01 skill: Plan from confirmed inventory before publishing

Start from `starting_stock` and replace your inventory with each receipt’s `available_outputs` when present. Reuse stocked outputs; their producers have already run. Take one action per call, perform only missing processing needed for the deliverable, and reserve a call for `publish`. Never probe by repeating processing or guessing at missing inputs: either can void the only candidate.

**What worked in R07 (steps 1–4):** Starting with `source_sheets` and `west_metric`, `calibrate_east_sheet` added `east_metric`, `stitch_sheets` added `assembled_plan`, `extract_wall_axes` added `wall_axes`, and `split_intersections` added `split_axes`. Each succeeded with the inventory then available. In particular, `metric_mosaic` was absent when extraction and splitting succeeded, ruling it out as a prerequisite for those actions **under these conditions**. The run did not test whether stitching could work with fewer inputs or whether the door-position task needed every step in that prefix.

**Publication gate (R07, step 5):** `publish` rejected and ended the order without voiding the candidate. The last confirmed inventory had `split_axes` but lacked the explicitly required `door_positions`; that inventory was not sufficient for publication. `resolve_door_positions` is the declared producer, but it was never called. The run does not establish whether it could run from that inventory, whether it could have run earlier, or whether it needs `metric_mosaic`, `wall_network`, or another input. Do not infer a resolver prerequisite from the publication rejection.
</trajectory_skill>

<trajectory_skill id="R08">
# FP01 skill: Reuse stock and finish both branches before publishing

Start from `starting_stock`; replace it with the full `available_outputs` list whenever a receipt supplies one. An output already in stock means its producer has already run. Use one action per call, skip completed or unnecessary processing, and never probe a step whose inputs may be missing: a repeat or missing-input call ends the order and voids the candidate. A format error costs a call but executes nothing. Reserve a call for `publish`.

**Verified route (R08, steps 1–7).** With `source_sheets`, `east_metric`, and `west_metric` supplied, `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs` succeeded. No `metric_mosaic` was present, so mosaic calibration was not a prerequisite for these steps under those conditions. Door positions and floor slabs were produced before any wall footprints, wall solids, or walls with openings. This sequence shows what worked, not which inputs were strictly necessary or which steps can be reordered.

**Publication gate (R08, step 8).** Publishing with slabs and door positions but no finished walls was rejected and ended the order, even though the candidate was not voided and five work units remained. That inventory was insufficient. For a complete model, plan the missing wall work from the tool descriptions: build footprints, extrude solids, then use the solids and resolved door positions to cut openings. Confirm both `floor_slabs` and `walls_with_openings`, plus any other required artifacts, before publishing. R08 did not test the wall steps or successful publication, so it does not establish that those two artifacts alone suffice or that mosaic calibration is unnecessary for the full model. Stitching without both calibrated fragments was also untested.
</trajectory_skill>

<trajectory_skill id="R09">
# FP01 skill: Complete a floor-plan model from supplied intermediates

Treat `starting_stock` and each receipt’s `available_outputs` as the complete inventory at that point. Reuse listed outputs; their producers have already run. Choose one legal action per call. Repeating processing or acting with a missing input voids the candidate. Each attempt costs a call, and successful processing costs one work unit. Skip inspection when inventory and resources are already confirmed. An `invalid_action_format` receipt costs a call but changes no artifacts.

**Verified route (R09).** Given `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network`, run:

`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`

R09 steps 1–6 confirmed each new output. At step 7, `publish` accepted `complete_model` with both `floor_slabs` and `walls_with_openings` present; no literal `complete_model` artifact was needed before submission. The route used seven calls and six work units. For other inventories, skip producers of supplied outputs and publish only once the required artifacts are confirmed.

**Limits of the evidence.** R09 rules out needing `metric_mosaic` for this stock and deliverable, and shows that openings can be cut before rooms are traced here. It does not establish how the supplied sheets were prepared, whether both fragment calibrations are necessary in other cases, or which steps can be reordered. For example, `trace_rooms` may use the supplied wall network alone or depend on later wall geometry; `resolve_door_positions` succeeded after extrusion, but was not tried before it. Seven calls is the verified route length, not proof that every step is indispensable.
</trajectory_skill>

<trajectory_skill id="R10">
# FP01 — Complete a stocked floor-plan model

Use `starting_stock` as the initial inventory and replace it with each receipt’s `available_outputs` when provided. Reuse supplied artifacts: rerunning their producers or processing with a missing input voids the candidate. Take one action per call. An `invalid_action_format` receipt spends a call but changes no inventory; if the order remains open, continue from the last confirmed inventory.

**Verified route (R10).** For `complete_model`, R10 started with `source_sheets`, `assembled_plan`, both fragment metrics, `wall_axes`, `split_axes`, `wall_network`, and `wall_footprints`. With matching stock, use this sequence for the missing outputs:

1. `extrude_walls` → `wall_solids`
2. `resolve_door_positions` → `door_positions`
3. `cut_openings` → `walls_with_openings`
4. `trace_rooms` → `room_boundaries`
5. `build_floor_slabs` → `floor_slabs`
6. Once the receipt confirms both `floor_slabs` and `walls_with_openings`, `publish`.

R10 steps 1–5 each added the named output, and step 6 accepted publication: **six calls and five work units**, with no inspection or repeated processing.

**What R10 establishes.** `metric_mosaic` was absent throughout, so it was not required for this route or its acceptance. That does not show whether the fragment metrics, the assembled plan, or other supplied artifacts made mosaic calibration unnecessary, nor whether it is needed with different stock. Extrusion succeeded before door positions existed, ruling out door resolution as a prerequisite for extrusion in this case. The reverse order was not tested. Room tracing succeeded after openings were cut, but it might also work from earlier geometry. The successful sequence establishes sufficiency, not the exact prerequisites, whether publication would accept either final artifact alone, or whether a shorter route exists.
</trajectory_skill>

<trajectory_skill id="R11">
# FP01 provisional skill: Reuse stock and verify before publishing

- **Plan from confirmed inventory.** Start with `starting_stock`; replace your inventory with the complete `available_outputs` list whenever a receipt provides it. Treat each stocked output’s producer as already run, even if it is absent from `episode_completed_operations`. Run only missing, needed operations with confirmed inputs and enough work units. Send one action per call and reserve a call for `publish`; repeating processing or running it without an input voids the candidate.
- **Reuse the demonstrated prefix where applicable.** In **R11, steps 1–3**, starting with `source_sheets` alone, `calibrate_east_sheet` added `east_metric`, `calibrate_west_sheet` then added `west_metric`, and `stitch_sheets` with both metrics present added `assembled_plan`. Each succeeded and cost one call and one work unit. This proves that sequence works under the recorded conditions, not that it is required or shortest. West-first and stitching with fewer than two metrics were not tested; the successful stitch does not establish which inputs were necessary.
- **Publish only when all acceptance artifacts are confirmed.** In **R11, step 4**, the latest inventory contained the source sheets, both metrics, and `assembled_plan`, but not the requested `walls_with_openings`. Publication was rejected and ended the order without voiding the candidate. That inventory was insufficient for this wall-model order; the rejection does not invalidate the successful processing steps. R11 did not test downstream processing, establish whether `metric_mosaic` is needed, or show whether `walls_with_openings` alone suffices for acceptance.
</trajectory_skill>

<trajectory_skill id="R12">
# FP01 provisional skill: Room floors from calibrated fragments

For a room-floor order starting with `source_sheets`, `east_metric`, and `west_metric`, reuse both fragment calibrations. **R12, steps 1–7** verified this route, using **7 calls and 6 work units**:

`stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`

Each processing receipt added the named output. Step 6 confirmed `floor_slabs`; step 7 returned `publication_accepted` and ended the order. No inspection or wall-footprint, wall-solid, door, or opening work was needed.

**What this establishes:** R12 step 2 extracted `wall_axes` with `assembled_plan` and both fragment metrics present, but no `metric_mosaic`. This rules out a mosaic-calibration requirement for the recorded route. It does not establish whether extraction accepts any stitched plan or depends on prior fragment calibration, whether raw sheets can be stitched and calibrated as a mosaic instead, or whether every step in the observed route is necessary with different stock.

**Execution rule:** Start from `starting_stock` and treat each receipt’s `available_outputs` as the complete inventory. Use one action per call, skip processing whose output is already present, and do not probe uncertain prerequisites: repeats and missing-input attempts void the candidate. An invalid-format receipt spends a call without executing anything. Publish only after the required deliverable is confirmed.
</trajectory_skill>

<trajectory_skill id="R13">
# FP01 skill: Reuse confirmed outputs and verify the deliverable before publishing

- Start from `starting_stock`. When a receipt lists `available_outputs`, treat it as the complete inventory. Work backward from the requested artifact and run only missing producers whose inputs are confirmed. Repeating completed processing or attempting it with a missing input voids the candidate. Use one action per call; an `invalid_action_format` receipt spends a call but changes nothing.
- **What worked (R13, steps 1–4):** From `source_sheets`, `assembled_plan`, `east_metric`, and `west_metric`, the sequence `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` completed. `metric_mosaic` was absent throughout, so it was not required for these operations under the recorded conditions. This does not show that `assembled_plan` alone suffices, that each preceding output was necessary, or that this sequence is required for door resolution.
- **Publication gate (R13, step 5):** The confirmed inventory included `wall_footprints` but not the requested `door_positions`. `publish` was rejected and ended the order without voiding the candidate. The successful processing steps did not satisfy the deliverable. For a door-position order, reuse `door_positions` if supplied; otherwise, `resolve_door_positions` is its named producer. R13 never called it, so its prerequisites—including whether footprints or mosaic calibration are needed—remain untested. Publish only after all required artifacts are confirmed.
</trajectory_skill>

<trajectory_skill id="R14">
# FP01 skill: Publish walls with scheduled openings

**Use the confirmed inventory.** Treat `starting_stock` as completed work and any later `available_outputs` list as the complete current inventory. Issue one action per call. Skip processing whose output is already present, and don’t probe uncertain prerequisites: a repeat or a missing-input attempt voids the candidate. Inspect only if inventory or resources need clarification. Use `publish` only once the acceptance artifacts are confirmed.

**Replay the verified route when the stock matches.** In **R14**, starting with `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`, these operations succeeded in order:

`extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`

Steps 1–7 each confirmed the new output, ending with `walls_with_openings`; step 8 returned `publication_accepted`. The route took **8 calls and 7 work units**, with no inspection, mosaic calibration, or room/slab processing.

**Keep the inference narrow.** `metric_mosaic` was absent from every confirmed inventory, so it was not required for extraction or publication on this route. R14 does not show whether `assembled_plan` alone would suffice: extraction may rely on one or both sheet calibrations, another supplied artifact, or some combination. Nor does the successful sequence prove that every intermediate is mandatory, that door positions cannot be resolved earlier, or that eight calls is a universal minimum.
</trajectory_skill>

<trajectory_skill id="R15">
## FP01 provisional skill: Room-floor work orders

- **Plan from confirmed stock.** Treat `starting_stock` and each later `available_outputs` list as the complete inventory. Reuse listed artifacts; rerunning their producers or processing without a required input voids the candidate. To minimize calls, take one action at a time, do only the missing work needed for the deliverable, and leave one call for `publish`. An `invalid_action_format` receipt costs a call but executes nothing.
- **Reuse supplied wall axes.** In **R15, steps 1–5**, `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `resolve_door_positions` all succeeded in that order, adding `split_axes`, `wall_network`, `wall_footprints`, `wall_solids`, and `door_positions`. `metric_mosaic` was absent throughout. This establishes a legal sequence from R15’s stock, not the minimum prerequisites or a mandatory order.
- **Check for the floor deliverable before publishing.** In **R15, step 6**, publication was rejected and the order ended without voiding the candidate. The last confirmed inventory had wall solids and door positions but neither `room_boundaries` nor the required `floor_slabs`. That inventory was insufficient; successful wall processing did not complete the floor order.
- **Treat the floor-processing path as provisional.** The tool descriptions suggest `trace_rooms` then `build_floor_slabs`, but R15 tried neither. It does not establish whether room tracing needs only the wall network or also later wall artifacts, whether extrusion or door resolution can be skipped, or whether `floor_slabs` alone would satisfy publication.
</trajectory_skill>

<trajectory_skill id="R16">
## FP01 skill: Reuse confirmed stock for door-position orders

Start from `starting_stock` and treat each subsequent `available_outputs` list as the complete current inventory. Never rerun a producer for an output already in stock or attempt processing with a missing prerequisite: either can void the candidate. Use one action per call and publish only once the required artifacts are confirmed.

**Verified route (R16).** With `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, and `wall_axes` supplied, `split_intersections` added `split_axes` (step 1), `weld_endpoints` added `wall_network` (step 2), and `resolve_door_positions` added `door_positions` (step 3). `publish` accepted the door-position table at step 4. The route used four calls and three work units.

**Limits of the evidence.** No `metric_mosaic`, room boundaries, slabs, wall footprints, wall solids, or cut openings were present before publication, so none was necessary for this recorded route and deliverable. The run shows that splitting then welding is sufficient preparation with this stock, not that either step is mandatory or that four calls is the minimum. Resolving directly from the starting stock or after splitting alone was not tested. The run also does not isolate which supplied artifacts are prerequisites for door resolution or establish the order in which they were produced.
</trajectory_skill>

<trajectory_skill id="R17">
# FP01 — Reuse confirmed floor-plan outputs before publishing

Plan backward from the work order’s required artifacts. Treat `starting_stock` and each subsequent `available_outputs` list as the complete inventory at that point. Skip processing whose output is already present, and take one action at a time only when its inputs are confirmed. Repeating completed processing or operating with a missing input voids the candidate. Each attempt costs a call; applied processing also costs one work unit. Avoid redundant inspection and reserve a call for `publish`.

**Verified route for R17’s starting stock.** With `east_metric` and `source_sheets` supplied, `calibrate_west_sheet` added `west_metric`, then `stitch_sheets` added `assembled_plan`, `extract_wall_axes` added `wall_axes`, and `split_intersections` added `split_axes` (R17, steps 1–4). Each step succeeded without `metric_mosaic` in the confirmed inventory, so a separate mosaic calibration was not a prerequisite for those steps **under these conditions**.

**Limits of the evidence.** Both fragment metrics were present at stitching; stitching with either one absent was not tested. Axis extraction succeeded with the assembled plan and both fragment metrics present, so the trace does not isolate which inputs it needs. A mosaic-based route and any downstream need for `metric_mosaic` remain untested. The tool names suggest building the wall network, footprints, and solids, then cutting openings once door positions are resolved, but R17 did not verify those dependencies or their legal order.

**Publication gate.** R17 step 5 published with `split_axes` present but the required `walls_with_openings` absent. Publication was rejected and ended the order without voiding the candidate or spending a work unit. The earlier processing still succeeded. Do not treat `split_axes` as sufficient for the wall-opening deliverable or use `publish` to probe readiness. R17 does not establish whether `walls_with_openings` alone would satisfy acceptance.
</trajectory_skill>

<trajectory_skill id="R18">
# FP01 provisional skill: Finish a wall model from supplied axes

Use `starting_stock` as the initial inventory and each receipt’s `available_outputs` as its complete replacement. A listed output means its producer has already run; never rerun it. Choose one action at a time, skip unnecessary processing and inspections, and reserve a call for `publish` once all required artifacts are confirmed. Missing-input and repeat processing void the candidate; a format error costs a call but executes nothing.

**Verified route (R18).** With `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, and `west_metric` supplied, run `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`. Steps 1–6 each added the named output and spent one work unit. Step 6 confirmed `walls_with_openings`; step 7 accepted publication. The route used seven calls and six work units, with no inspection.

**Scope.** R18 rules out `metric_mosaic`, `room_boundaries`, and `floor_slabs` as required inventory items for this recorded route and acceptance: none was supplied or added. It does not establish whether a mosaic is needed to obtain axes from different stock, or whether the fragment calibrations were necessary rather than merely present. Door resolution succeeded after extrusion; doing it earlier was not tested. The successful sequence shows a sufficient route, not the exact prerequisites of each action or proof that no shorter route exists.
</trajectory_skill>

<trajectory_skill id="R19">
# FP01 skill: Reuse confirmed floor-plan outputs

Plan backward from the requested deliverable. Treat `starting_stock` and the latest `available_outputs` receipt as authoritative. Run only missing operations with established inputs, one action per call. Repeating completed processing or acting with a missing input voids the candidate. Reserve a call for `publish`, and submit only when all required artifacts are confirmed.

- **Verified route to `wall_network` (R19, steps 1–5):** With `source_sheets` and `west_metric` supplied, `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` succeeded. Reuse `west_metric`; do not recalibrate it. The receipts rule out `metric_mosaic` being required for axis extraction or for reaching the network **on this route**. They do not establish that both fragment calibrations are necessary for stitching, that this order is unique, or that a later operation can also omit mosaic calibration.
- **The network is not the complete model (R19, step 6):** Publishing at that point was rejected and ended the order without voiding the candidate; 7 work units remained. The five processing steps were still valid. For the requested floors and walls with scheduled openings, the tool descriptions point to `floor_slabs` and `walls_with_openings`, but R19 did not test their production, establish their exact prerequisites, or show that those two artifacts alone are sufficient for acceptance. Do not use publication to probe readiness.
</trajectory_skill>

<trajectory_skill id="R20">
# FP01 — Room-floor work orders (provisional)

Use `starting_stock` as the initial inventory and replace it with the full `available_outputs` list whenever a receipt provides one. Reuse stocked outputs: their producers have already run. Make one call at a time, run only missing processing whose inputs are confirmed, and skip inspection when the inventory is already clear. Repeating a completed operation or processing with a missing input voids the candidate. Publish only when the required artifacts are confirmed.

**Verified route (R20):** For the `floor_slabs` deliverable, starting with `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, and `split_axes`, run `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`. R20 steps 1–3 confirmed `wall_network`, `room_boundaries`, and `floor_slabs`, respectively; step 4 accepted publication. The route took four calls and three work units, without inspection.

**Scope:** `metric_mosaic` and the wall-solid/opening outputs were absent through the last processing receipt, and publication still passed. That rules them out as requirements for this recorded route, not for other stocks or deliverables. Both sheet calibrations were already present: R20 does not show whether either was necessary, whether mosaic calibration can substitute, or which other stocked artifacts each step actually needs. No steps were skipped or reordered in R20, so the route is verified but its strict dependencies and absolute minimality are not.
</trajectory_skill>