---
name: dependency-fp09-r06
description: |
  Provisional Skill: Room Floor Slab Preparation with Structural Base Reuse
---

### Provisional Skill: Room Floor Slab Preparation with Structural Base Reuse

**Supported Rules:**
- **Trace Rooms First:** To generate `room_boundaries` via `trace_rooms`, which is required before building floor slabs. The trajectory failed at `publish` because `floor_slabs` were not yet produced, indicating `trace_rooms` (and its dependency on `assembled_plan`) was incomplete or missing.
- **Stitch Sheets Early:** `stitch_sheets` must precede `extract_wall_axes` to ensure a unified `assembled_plan` is available for axis extraction. This was correctly executed in the trajectory (steps 2–3).
- **Avoid Premature Publication:** `publish` requires all deliverables (e.g., `floor_slabs`) to be confirmed in inventory. The attempt at step 4 failed because `floor_slabs` were never generated.

**Applicability:**
- This skill applies to tasks requiring `floor_slabs` from enclosed rooms. The trajectory shows that `trace_rooms` is a critical missing step in this instance, as `room_boundaries` were not observed in available outputs.

**Unresolved Cases:**
- **Untested Possibility:** Could `build_wall_footprints` or `extrude_walls` indirectly contribute to room boundary inference? Not ruled out, but untested here.
- **Ruled Out:** Direct publication without `floor_slabs` is invalid (step 4). Also, `calibrate_east_sheet` was unnecessary here, as `east_metric` was already in `starting_stock`.

**Citations:**
- Trajectory R06: Failed `publish` due to missing `floor_slabs`, despite `assembled_plan` and `wall_axes` being present.  
- Observations confirm `trace_rooms` (producing `room_boundaries`) is a prerequisite for `build_floor_slabs`.  

**Alternative Explanations Preserved:**  
Other workflows (e.g., using `wall_network` from `weld_endpoints`) might achieve similar outcomes, but this instance’s failure highlights the necessity of explicit room boundary tracing.

[reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]

## Purpose
Generate room floor slabs by reusing the structural base preparation workflow and tracing room boundaries.

## When to Use
When room floor slabs are required, and the structural base (assembled plan and processed axes) has already been prepared via `process-structural-axes`.

## Inputs / Expected Context
- `east_metric` and `west_metric` (from prior calibration of drawing fragments)

## Workflow
1. Reuse the `process-structural-axes` skill to calibrate fragments, assemble the plan, and process wall axes.
2. Identify enclosed rooms and their boundaries using `trace_rooms` to produce `room_boundaries`.
3. Build floor slabs for each room using `build_floor_slabs`.

## Verification
Confirm `floor_slabs` is present in the inventory and `room_boundaries` are validated as structurally coherent.

## Constraints / Guardrails
- This operation must follow the structural base preparation workflow (`process-structural-axes`).
- Repeating structural base preparation steps after this operation voids the candidate.

## Output
`floor_slabs` (room floor slabs)
