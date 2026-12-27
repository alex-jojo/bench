---
name: dependency-fp03-r12
description: |
  **Provisional Skill:**
---

The trajectory establishes that the required output `floor_slabs` is achieved by sequentially executing `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs`, followed by `publish`. The observations confirm that all steps were successfully completed (no irreversible failures), and the final publication was accepted (`task_success`: true).  

**Established Conditions:**  
- The `build_floor_slabs` tool is the sole method to produce `floor_slabs` (no alternative tools in the inventory).  
- The preparatory steps (`split_intersections`, `weld_endpoints`, `trace_rooms`) are necessary for `build_floor_slabs` to function correctly, as their outputs (`split_axes`, `wall_network`, `room_boundaries`) are required inputs for the final step.  
- The final `publish` action is valid because all required artifacts (`floor_slabs`) are confirmed in the inventory.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested:** Could there be an alternative pathway to generate `floor_slabs` without `build_floor_slabs` (e.g., using `stitch_sheets` or `calibrate_mosaic`)? The evidence rules this out because no tool in the inventory produces `floor_slabs` other than `build_floor_slabs`.  
- **Ruled-Out:** Reusing previously completed outputs (e.g., `assembled_plan`) is invalid for `build_floor_slabs`, as the trajectory shows the tool requires `room_boundaries` (from `trace_rooms`) rather than direct reuse of `assembled_plan`.  

**Alternative Explanations:**  
- The order of `split_intersections` and `weld_endpoints` might not be strictly required, but their outputs (`split_axes`, `wall_network`) are explicitly needed for `trace_rooms` and `build_floor_slabs`.  
- The success of `publish` could depend on the availability of `floor_slabs`, which is confirmed in the final inventory. No other artifact (e.g., `metric_mosaic`) is critical for acceptance.  

**Key Rule:**  
The sequence of preparatory steps (`split_intersections` → `weld_endpoints` → `trace_rooms`) is necessary to enable `build_floor_slabs`, as their outputs are prerequisites for the final output. This is supported by the trajectory’s successful execution and the absence of alternative pathways.

# Resolve Floor Slabs

## Purpose
Construct the room floor slabs using wall axes, split intersections, and room boundaries.

## When to Use
When wall axes, split intersection axes, and room boundaries are available to define floor slab geometry in model coordinates.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- room_boundaries: Enclosed room boundaries from the plan

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. Apply [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions] to calculate door positions
3. Use room_boundaries to define room boundaries for floor slab construction
4. Execute build_floor_slabs to generate floor_slabs output
5. Confirm floor_slabs is produced and confirmed in the inventory
6. Publish the final output

## Verification
Check that floor_slabs is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes, split_axes, and room_boundaries to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid room_boundaries context

## Output
floor_slabs: Room floor slabs constructed using wall axes, split intersections, and room boundaries in model coordinates
