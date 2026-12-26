---
name: dependency-fp09-r14
description: |
  Wall openings workflow with subset preprocessing
---

### Skill: Wall Openings Workflow with Subset Preprocessing  
**Purpose**  
Prepare wall network foundations and delegate core wall opening generation to a standardized workflow.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `assembled_plan`, `wall_axes`, and `source_sheets` are available in starting stock.  

**Inputs / Expected Context**  
- `assembled_plan` (from prior sheet stitching)  
- `wall_axes` (from axis extraction)  
- Available work units for three preprocessing steps and one workflow call.  

**Workflow**  
1. **Split Intersections**: Execute `split_intersections` on `wall_axes` to generate `split_axes`.  
2. **Weld Endpoints**: Run `weld_endpoints` to create `wall_network`.  
3. **Build Wall Footprints**: Apply `build_wall_footprints` to establish foundational wall structures.  
4. [reuse skill: wall-openings-workflow | when: wall_network and door_positions | provides: walls_with_openings]  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after workflow execution.  
- Ensure `wall_network` is available before workflow invocation.  

**Constraints / Guardrails**  
- Requires `assembled_plan` and `wall_axes` as foundational inputs.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover three preprocessing steps and one workflow call.  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
