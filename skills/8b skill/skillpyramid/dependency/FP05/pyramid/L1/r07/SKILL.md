---
name: dependency-fp05-r07
description: |
  Floor Slab Construction with Wall Network Reuse
---

### Provisional Skill: Floor Slab Construction Dependency  
**Purpose**  
Construct floor slabs by calibrating drawing fragments, assembling the plan, and leveraging a standardized wall network workflow to ensure geometric consistency.  

**When to Use**  
This skill is required when the inventory lacks `floor_slabs` and the target deliverable depends on room boundaries or wall networks. It reuses a canonical wall network construction process to avoid redundant geometry resolution.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `split_axes` (from split intersections)  

**Workflow**  
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to prepare the drawing fragments.  
2. **Assemble Plan**: Use `stitch_sheets` to register the fragments into a unified `assembled_plan`.  
3. **Construct Wall Network**:  
   [reuse skill: construct-wall-network | when: wall network construction required | provides: wall_network]  
4. **Build Floor Slabs**: Apply `build_floor_slabs` to generate the final `floor_slabs` output.  

**Verification**  
Confirm the presence of `floor_slabs` in the inventory after execution. The wall network construction step ensures geometric consistency for downstream operations.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if any intermediate output (`wall_axes`, `split_axes`) is missing.  

**Output**  
- `floor_slabs`: Constructed floor slabs dependent on a resolved wall network.
