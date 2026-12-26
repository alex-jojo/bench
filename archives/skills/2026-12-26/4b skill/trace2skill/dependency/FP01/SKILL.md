---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Required Workflow
1. Always call `stitch_sheets` to register fragments before calibration
2. Must call `calibrate_mosaic` after assembling plan to produce `metric_mosaic`
3. Execute `extrude_walls` first to generate `wall_solids`
4. Then call `resolve_door_positions` to locate openings
5. Finally, use `cut_openings` to produce `walls_with_openings`

### Validation Check
Before publishing, confirm:
- `metric_mosaic` is present
- `assembled_plan` is properly registered
- No missing calibration steps
- `wall_solids` is present before `cut_openings`
- `door_positions` is in inventory

### Do Not Assume Artifacts Sufficient
Avoid skipping calibration steps or assuming `assembled_plan` alone meets deliverable requirements. Always verify all dependencies through tool calls.



### Reuse Starting Stock
Always check available_outputs first. Reuse pre-existing outputs like `assembled_plan`, `split_axes`, and `wall_network` when they match the target deliverable.

### Follow Dependency Order
Process in this sequence: walls → doors → openings → rooms → floors. This ensures structural dependencies are resolved before final steps.

### Avoid Redundant Processing
Skip tools not required for the deliverable. Only use processing steps that directly contribute to the target output.

Follow strict processing order: calibrate east/west sheets → stitch → extract axes → resolve doors. Reuse east_metric/west_metric from starting stock. Verify door_positions and wall_axes in available_outputs before publishing.



1. Always check starting_stock for pre-existing calibration outputs (east_metric/west_metric) before running calibrate_* tools
2. Process independent operations (e.g. axis extraction, endpoint welding) before room-specific steps
3. Follow: calibrate fragments → assemble plan → develop wall network → trace rooms → build slabs
4. When reordering operations, ensure all required inputs for a step are available in confirmed inventory before executing it



### Processing Sequence
Follow this order: calibration → stitching → axis extraction → intersection splitting → opening cutting. Missing any step (e.g., `cut_openings`) will prevent final output generation.

### Critical Operations
Perform `cut_openings` when `walls_with_openings` is required. Do not assume outputs are available; explicitly run all necessary tools to generate required artifacts.



## Artifact Verification
Always check available_outputs for required artifacts (e.g. `walls_with_openings`) before publishing. Use `inspect` to confirm all processing steps in the correct order.

## Dependency Order
Resolve door positions first, then apply `cut_openings` to create `walls_with_openings`. This ensures the final deliverable includes all required modifications.
