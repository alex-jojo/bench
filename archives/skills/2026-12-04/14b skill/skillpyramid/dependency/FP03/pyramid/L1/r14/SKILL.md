---
name: dependency-fp03-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Floor-Slab Workflow
---

### Provisional Skill: Floor-Plan Model Assembly with Reused Floor-Slab Workflow

**Supported Rules**  
- **Sequence Requirement**: To deliver `complete_model` (room floors + walls with door openings), the following steps are required in this order:  
  1. `build_wall_footprints` → `extrude_walls` (to generate `wall_solids`).  
  2. [reuse skill: calibrate-stitch-process-axes-trace-build | when: generating room boundaries and floor slabs | provides: room_boundaries and floor_slabs]  
  3. `resolve_door_positions` → `cut_openings` (requires `wall_solids` and `door_positions`).  
  4. `publish` (only valid when `floor_slabs`, `walls_with_openings`, and all required inputs are confirmed).  

- **Inventory Dependency**:  
  - `extrude_walls` depends on `wall_footprints` (produced by `build_wall_footprints`).  
  - `cut_openings` depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
  - `publish` requires `floor_slabs` and `walls_with_openings` in inventory.  

**Unresolved Cases**  
- **Alternative Paths**: The trajectory does not test whether `trace_rooms` could be skipped if `room_boundaries` are already present in `starting_stock`.  
- **Reordering**: It is untested whether `resolve_door_positions` could precede `extrude_walls` (e.g., if door positions are known before wall solids are generated).  

**Evidence**  
- Trajectory **R14** confirms the above sequence succeeded with `task_success: true`.  
- Repeating steps (e.g., re-running `build_wall_footprints`) would void the candidate, as per `processing is single-use`.  
- `inspect` could infer prior steps from `starting_stock` (e.g., `wall_network` and `split_axes` were already present).  

**Constraints**  
- Do not repeat operations (e.g., `extrude_walls` cannot be rerun).  
- Ensure `work_units` ≥ 1 for processing steps; `inspect`/`publish` cost 0.  
- The reuse reference assumes `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network` are already available in `starting_stock`.  
- Cannot be used if wall_solids or door_positions are already required in the workflow.
