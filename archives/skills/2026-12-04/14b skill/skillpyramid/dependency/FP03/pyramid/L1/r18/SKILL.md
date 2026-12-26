---
name: dependency-fp03-r18
description: |
  Provisional Skill: Floor-Plan Model Completion with Reused Floor-Slab Workflow
---

### Provisional Skill: Floor-Plan Model Completion with Reused Floor-Slab Workflow

**Supported Rules**  
1. **Sequence Dependency**: To deliver `complete_model` (room floors + walls with door openings), the following steps are required in this order:  
   - [reuse skill: calibrate-stitch-process-axes-trace-build | when: uncalibrated fragments + calibration data | provides: floor_slabs + room_boundaries]  
   - `build_wall_footprints` (produces `wall_footprints`)  
   - `extrude_walls` (requires `wall_footprints` to generate `wall_solids`)  
   - `resolve_door_positions` (produces `door_positions` for `cut_openings`)  
   - `cut_openings` (requires `wall_solids` and `door_positions` to produce `walls_with_openings`)  
   - `publish` (only valid when `floor_slabs` and `walls_with_openings` are in inventory).  

2. **Inventory Validation**: The `inspect` tool could confirm inventory completeness before `publish`, but trajectory R18 proceeded directly.  

**Applicability**  
- This sequence applies to work orders requiring `complete_model` with the same starting_stock (e.g., `assembled_plan`, `wall_network`, `split_axes`).  
- Assumes `wall_footprints` and `door_positions` are not pre-existing in `starting_stock`.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative orders (e.g., `extrude_walls` before `build_wall_footprints`) or reuse of pre-existing `wall_solids` from other operations.  
- **Ruled Out**: No evidence supports skipping `resolve_door_positions` or `cut_openings` (trajectory R18 failed if these steps were omitted).  

**Citations**  
- Trajectory R18 (success): Steps 1–5 confirmed the sequence, with `publish` triggered after all required outputs were present.  
- Starting_stock included `wall_network` and `split_axes`, but no `wall_solids` or `walls_with_openings`—indicating these steps were missing and required.  

**Note**: A single trajectory cannot confirm universal rules. Alternative paths (e.g., using `inspect` to validate inventory) remain plausible.
