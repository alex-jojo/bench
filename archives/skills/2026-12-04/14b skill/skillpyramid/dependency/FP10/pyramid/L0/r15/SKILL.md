---
name: dependency-fp10-r15
description: |
  Provisional Skill: Floor Slab Production Workflow
---

### Provisional Skill: Floor Slab Production Workflow

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, execute `build_floor_slabs` **after** `trace_rooms` has generated `room_boundaries`. This ensures the room boundaries are defined before constructing floor slabs.

**Applicability:**  
- Observed in trajectory **R15** where `trace_rooms` (step 1) produced `room_boundaries`, but `build_floor_slabs` was never executed. The attempt to `publish` failed because `floor_slabs` were missing from the inventory.  
- The `starting_stock` already included `wall_network` and other derived outputs, but `floor_slabs` require explicit processing via `build_floor_slabs`.

**Unresolved Cases:**  
- No evidence confirms whether `build_floor_slabs` depends on other outputs (e.g., `wall_solids` or `wall_footprints`). Alternative workflows (e.g., reordering steps) remain untested.  
- The failure in R15 does not rule out scenarios where `build_floor_slabs` might be redundant if `room_boundaries` are already implicitly defined by other operations.

**Key Constraints:**  
- `build_floor_slabs` must be executed **before** `publish` to satisfy the required output `floor_slabs`.  
- Repeating or skipping `build_floor_slabs` would void the candidate (per public rules).  

**Cited Observations:**  
- Trajectory R15: `publish` failed due to missing `floor_slabs` despite `room_boundaries` being present.  
- `build_floor_slabs` is the **only** tool producing `floor_slabs` (per tool definitions).
