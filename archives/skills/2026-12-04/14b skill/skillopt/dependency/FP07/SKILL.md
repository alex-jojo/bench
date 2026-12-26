

## Processing Order Discipline
Follow this dependency chain: calibrate fragments → stitch → extract axes → split intersections → weld endpoints → generate wall structures → cut openings → build floors/resolve doors. Execute steps in sequence, reusing existing outputs from `starting_stock` to avoid redundant processing.

## Prerequisite Validation
Always verify that all required outputs for the deliverable are explicitly present in `available_outputs` before attempting submission. For example, `complete_model` requires `walls_with_openings` and `floor_slabs`.

## Inventory Inspection
Use the `inspect` tool before critical actions to confirm available_outputs. This prevents irreversible failures from missing inputs and ensures only necessary operations are performed.

## Submission Criteria
Only use the `publish` tool when: 1) All required_output artifacts are confirmed in `available_outputs` via inspect, and 2) No further processing is needed. Double-check task specifications before submission.
