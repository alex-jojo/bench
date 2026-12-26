---
name: complete-model-assembly-workflow
description: |
  Assemble a complete model requiring synchronized floor slabs and wall openings with dependencies on room boundaries and assembled plans
---

### Complete Model Assembly Workflow  

**Purpose**  
Ensure all prerequisites for a complete model are met, including synchronized floor slabs, walls with openings, and a validated assembled plan.  

**When to Use**  
When constructing a final deliverable requiring `floor_slabs`, `walls_with_openings`, and `assembled_plan` in confirmed inventory.  

**Inputs / Expected Context**  
- `starting_stock` must include `wall_network` or `wall_footprints`  
- `assembled_plan` (from `stitch_sheets` or `calibrate_mosaic`)  
- `room_boundaries` (via `trace_rooms`)  

**Workflow**  
1. **Room Boundary Setup:** Use `trace_rooms` to derive `room_boundaries` for floor slab construction.  
2. **Floor Slab Creation:** Execute `build_floor_slabs` using `room_boundaries`.  
3. **Wall Network Validation:**  
   - If `wall_network` is in `starting_stock`, proceed to `extrude_walls`.  
   - If not, use `build_wall_footprints` → `extrude_walls` to generate `wall_solids`.  
4. **Door Positioning:** Run `resolve_door_positions` using `wall_network` (from step 3 or `starting_stock`).  
5. **Wall Openings:** Execute `cut_openings` to produce `walls_with_openings` from `wall_solids` and `door_positions`.  
6. **Final Assembly:** Confirm `assembled_plan` is present (via `stitch_sheets` or `calibrate_mosaic`).  
7. **Publish:** Only call `publish` when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are all confirmed in inventory.  

**Verification**  
- Check inventory for `floor_slabs`, `walls_with_openings`, and `assembled_plan`.  
- Confirm `cut_openings` executed after `resolve_door_positions`.  
- Validate `trace_rooms` preceded `build_floor_slabs`.  

**Constraints / Guardrails**  
- `wall_network` must be available or derivable before `extrude_walls`.  
- `assembled_plan` is required for publication, even if `wall_network` is precomputed.  
- If `wall_network` is missing, `build_wall_footprints` must be executed explicitly.  

**Output**  
A confirmed `complete_model` deliverable with `floor_slabs`, `walls_with_openings`, and `assembled_plan` all validated in inventory.
