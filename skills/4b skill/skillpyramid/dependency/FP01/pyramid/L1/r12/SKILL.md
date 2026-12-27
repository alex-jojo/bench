---
name: dependency-fp01-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` is required to produce `floor_slabs` for all enclosed rooms, culminating in the publication of the deliverable.  

**Observations Establish:**  
- The trajectory confirms that `floor_slabs` (the required output) is generated via `build_floor_slabs` after prior steps (e.g., `stitch_sheets`, `trace_rooms`) establish room boundaries and wall networks.  
- The final `publish` action is accepted, validating that all artifacts (`floor_slabs`, `room_boundaries`, `wall_network`, etc.) are in the inventory.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `build_floor_slabs` be bypassed by directly generating `floor_slabs` from `source_sheets` without tracing rooms or welding walls?  
- **Ruled-Out:** The trajectory explicitly uses `trace_rooms` and `weld_endpoints` to derive `room_boundaries` and `wall_network`, which are prerequisites for `build_floor_slabs` (per tool dependencies). Alternative paths (e.g., skipping `stitch_sheets`) would violate the single-use processing rule or fail to meet the required output.  

**Alternative Explanations:**  
- The success of `publish` depends on the completeness of the inventory, not the specific order of steps. For example, `split_intersections` could theoretically be reordered relative to `extract_wall_axes` without affecting the final outcome.  
- The `work_units` and `remaining_calls` decrease consistently, but this reflects resource management, not the validity of the skill itself.  

**Key Rule:**  
The required output `floor_slabs` is only achievable through the specified chain of operations, as no other tool in the inventory produces it directly.

# Wall Modification

## Purpose
Provide a reusable capability to modify walls, resolve openings, and create floor slabs in a coordinated workflow.

## When to Use
When adjusting wall structures, positioning openings, or generating floor slabs as part of a larger architectural model.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
1. **Stitch sheets** to align drawing fragments in a common frame.
2. **Extract wall axes** to define wall alignment across the plan.
3. **Split intersections** to break axes at crossings and junctions.
4. **Weld endpoints** to join coincident endpoints into a wall network.
5. **Trace rooms** to identify enclosed rooms and their boundaries.
6. [reuse skill: wall_modification | when: trace_rooms | provides: resolve_door_positions, cut_openings, build_floor_slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
