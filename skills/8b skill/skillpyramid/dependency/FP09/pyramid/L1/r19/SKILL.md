---
name: dependency-fp09-r19
description: |
  Completes a floor-plan model by generating walls with openings and floor slabs
---

### Skill: Completes a Floor-Plan Model by Generating Walls with Openings and Floor Slabs

**Purpose**  
Produce a complete floor-plan model by generating walls with openings and floor slabs through coordinated workflows.  

**When to Use**  
- Required when finalizing a floor-plan model with structural walls and flooring.  
- Valid when `wall_network` and `room_boundaries` are available as foundational inputs.  

**Inputs / Expected Context**  
- `wall_network` (from wall processing)  
- `room_boundaries` (for floor slab construction)  
- Available work units for wall openings workflow and floor slab generation.  

**Workflow**  
1. **Generate Walls with Openings**:  
   [reuse skill: wall-openings-workflow | when: walls_with_openings is needed | provides: walls_with_openings]  

2. **Build Floor Slabs**:  
   Apply `build_floor_slabs` to `room_boundaries` to create `floor_slabs`.  

**Verification**  
- Confirm `walls_with_openings` and `floor_slabs` appear in `available_outputs` after both steps.  
- Ensure no missing prerequisites (e.g., `wall_network` before wall openings workflow).  

**Constraints / Guardrails**  
- Requires `wall_network` and `room_boundaries` as foundational inputs.  
- Cannot reuse `walls_with_openings` or `floor_slabs` if already produced in the inventory.  
- Work units must cover two processing steps (wall openings workflow and floor slab construction).  

**Output**  
- `walls_with_openings` and `floor_slabs` for publication as a complete floor-plan model.
