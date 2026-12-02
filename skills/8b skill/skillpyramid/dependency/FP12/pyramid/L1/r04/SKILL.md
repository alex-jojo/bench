---
name: dependency-fp12-r04
description: |
  Ensure floor slabs are built and door positions are resolved before publishing, with explicit reuse of door position calculation.
---

### Provisional Skill: Ensure Floor Slabs and Door Positions Before Publishing  
**Purpose**  
Verify that `floor_slabs` are built and door positions are resolved before attempting to publish the `complete_model` deliverable.  

**When to Use**  
When the starting inventory lacks `floor_slabs` or `door_positions`, and the workflow requires physical floor elements and door alignment for final output.  

**Inputs / Expected Context**  
- Valid wall geometry (`wall_solids` or `wall_network`)  
- No missing `floor_slabs` in the inventory  

**Workflow**  
1. [reuse skill: resolve-door-positions | when: wall geometry is resolved | provides: door positions]  
2. Confirm `door_positions` appears in `available_outputs`  
3. Execute `build_floor_slabs` to generate floor slabs  
4. Proceed to `publish` only after both `floor_slabs` and `door_positions` are confirmed  

**Verification**  
Check that `door_positions` and `floor_slabs` are present in `available_outputs` before submission.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (network or solids)  
- Must precede `build_floor_slabs` and `publish` in workflows requiring door alignment  
- Cannot operate if `door_positions` or `floor_slabs` are missing from inventory  

**Output**  
Ensures `floor_slabs` and `door_positions` are available for successful `publish` of `complete_model`
