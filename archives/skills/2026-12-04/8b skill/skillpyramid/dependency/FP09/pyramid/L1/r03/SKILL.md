---
name: dependency-fp09-r03
description: |
  Skill: **Mandatory Floor Slab Construction for Complete Model with Wall Openings**
---

### Skill: **Mandatory Floor Slab Construction for Complete Model with Wall Openings**  
**Purpose**  
Ensure `floor_slabs` are generated via `build_floor_slabs` before publication, while integrating wall openings workflow for complete model validation.  

**When to Use**  
- Required when `floor_slabs` and `walls_with_openings` are prerequisites for the target deliverable.  
- Valid when `room_boundaries` (from `trace_rooms`) and `wall_network` (from wall processing) are available.  

**Inputs / Expected Context**  
- `room_boundaries` (from `trace_rooms`)  
- `wall_network` (from wall processing workflows)  
- Available work units for two processing steps: floor slab construction and wall openings workflow.  

**Workflow**  
1. **Execute Wall Openings Workflow**:  
   [reuse skill: wall-openings-workflow | when: wall_solids available | provides: walls_with_openings]  
   - Ensures walls_with_openings is generated via extrusion, door positioning, and cutting.  
2. **Build Floor Slabs**:  
   - Apply `build_floor_slabs` to `room_boundaries` to produce `floor_slabs`.  

**Verification**  
- Confirm `floor_slabs` and `walls_with_openings` appear in `available_outputs` after all steps.  
- Validate no missing prerequisites (e.g., `room_boundaries` before floor slab construction).  

**Constraints / Guardrails**  
- Requires `room_boundaries` and `wall_network` as foundational inputs.  
- Cannot reuse `floor_slabs` if already produced in the inventory.  
- Work units must cover two processing steps (wall openings workflow, floor slab construction).  

**Output**  
- `floor_slabs` and `walls_with_openings` as prerequisites for publication.
