---
name: dependency-fp06-r19
description: |
  Ensure floor slabs are built when room boundaries exist before publication.
---

### Floor Slab Enforcement

**Purpose**  
Enforce the requirement to build floor slabs when room boundaries are present to ensure successful publication.

**When to Use**  
When the target deliverable requires `floor_slabs` and `room_boundaries` is already in the inventory.

**Inputs / Expected Context**  
- `room_boundaries` (from `trace_rooms`)  
- `assembled_plan`  
- `metric_mosaic`  

**Workflow**  
1. **Check Inventory**: Verify `room_boundaries` exists in the inventory.  
2. **Reuse Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: wall network, footprints, and openings]  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.  
4. **Publish**: Proceed to `publish` once `floor_slabs` is confirmed in the inventory.  

**Verification**  
Confirm the presence of `floor_slabs` in the inventory after `build_floor_slabs` execution.

**Constraints / Guardrails**  
- Must be executed in the specified order.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites for wall preparation.  
- Cannot be repeated after completion due to single-use processing rules.  

**Output**  
- `floor_slabs`  
- `walls_with_openings` (via wall-preparation-sequence)  
- `wall_network` (via wall-preparation-sequence)
