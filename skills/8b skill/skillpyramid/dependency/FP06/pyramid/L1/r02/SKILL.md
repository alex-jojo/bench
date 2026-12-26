---
name: dependency-fp06-r02
description: |
  Skill: Floor Slab Construction Dependency Chain with Reused Wall Preparation
---

### Skill: Floor Slab Construction Dependency Chain with Reused Wall Preparation  
**Applicability:** When the target deliverable is `floor_slabs` and the starting inventory includes `assembled_plan` and `metric_mosaic`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. **Reuse Wall Preparation Sequence**:  
   [reuse skill: wall-preparation-sequence | when: wall axes and split axes are available | provides: wall_network, wall_footprints, wall_solids, door_positions, walls_with_openings]  
2. **Trace Rooms**: Use `trace_rooms` to identify room boundaries from the wall network.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate the final floor slabs output.  

**Verification**  
Confirm the presence of `floor_slabs` in the inventory after execution.  

**Constraints / Guardrails**  
- Must be executed in the specified order.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot be repeated after completion due to single-use processing rules.  

**Output**  
- `floor_slabs`
