---
name: dependency-fp05-r02
description: |
  Provisional Skill: Floor Slab Construction Dependency Chain with Wall Network Reuse
---

### Provisional Skill: Floor Slab Construction Dependency Chain  
**Rule**: To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. [reuse skill: construct-wall-network | when: wall_network needed | provides: wall_network]  
3. **Build wall footprints** (`build_wall_footprints`) to obtain `wall_footprints`.  
4. **Trace rooms** (`trace_rooms`) to identify `room_boundaries`.  
5. **Build floor slabs** (`build_floor_slabs`) using `room_boundaries` and `wall_footprints`.  
6. **Publish** (`publish`) the final deliverable.  

**Observations**:  
- The trajectory (R02) confirms this chain is valid, with each step’s output enabling the next (e.g., `assembled_plan` → `wall_network`).  
- The `floor_slabs` output is only available after `trace_rooms` and `build_wall_footprints`, ruling out alternative paths that skip these steps.  

**Unresolved Case**:  
- The order of `build_wall_footprints` (step 3) and `trace_rooms` (step 4) remains critical. While the trajectory shows `build_wall_footprints` precedes `trace_rooms`, alternative workflows might prioritize `trace_rooms` first, but this would void the chain (as `trace_rooms` depends on `wall_network` from `construct-wall-network`).  

**Applicability**:  
This chain applies to instances where `floor_slabs` are the target output and the starting stock includes `east_metric`, `source_sheets`, and `west_metric`.  

**Citation**: Trajectory R02 (FP05) demonstrates the chain’s validity, with `floor_slabs` successfully published after all prerequisites.
