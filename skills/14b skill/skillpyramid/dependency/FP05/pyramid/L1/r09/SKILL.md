---
name: dependency-fp05-r09
description: |
  Provisional Skill: Floor-Plan Model Completion with Wall Network Preparation
---

### Provisional Skill: Floor-Plan Model Completion with Wall Network Preparation

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **reuse wall-network-preparation** [reuse skill: wall-network-preparation | when: assembled_plan + calibration | provides: wall_network], then **extrude walls** to generate solids, **resolve door positions**, **cut openings** in walls, **trace room boundaries**, and **build floor slabs**. Finalize with `publish` when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.

**Applicability:**  
- **Dependencies:**  
  - `extrude_walls` requires `wall_footprints` (available in starting_stock).  
  - `cut_openings` depends on `wall_solids` (produced by `extrude_walls`).  
  - `trace_rooms` needs `wall_network` (produced by `wall-network-preparation`).  
  - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  

- **Ordering:**  
  The sequence `wall-network-preparation → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs` ensures prerequisites are met for subsequent steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? This trajectory does not test this.  
- **Evidence-Ruled-Out:** Repeating prior steps (e.g., rerunning `extrude_walls`) is invalid, as confirmed by the "single-use" rule and the trajectory’s irreversible progress.  

**Instance-Specific Context:**  
Trajectory **R09** (instance `FP05`) succeeded using this workflow. However, a single example cannot confirm universal rules—alternative paths (e.g., reordering independent steps like `calibrate_mosaic` or `stitch_sheets`) remain untested.  

**Preserved Alternatives:**  
- Whether `split_axes` or `weld_endpoints` could substitute for `wall_network` in `trace_rooms`.  
- If `door_positions` could be derived from `wall_axes` instead of `resolve_door_positions`.  

This skill reflects observed dependencies in **R09** but avoids overgeneralization.
