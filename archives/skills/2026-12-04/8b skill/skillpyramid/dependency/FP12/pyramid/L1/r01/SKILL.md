---
name: dependency-fp12-r01
description: |
  Provisional Skill: Door Position Resolution Dependency Chain with Reused Atomic Operation
---

### Provisional Skill: Door Position Resolution Dependency Chain  
**Purpose**  
Establish a validated workflow for resolving door positions using a reusable atomic operation.  

**When to Use**  
When starting with `assembled_plan` and `source_sheets` to ensure wall geometry is fully resolved before locating openings. Requires sequential execution of geometry resolution steps.  

**Inputs / Expected Context**  
- `assembled_plan` (from `stitch_sheets`)  
- `source_sheets` (pre-calibrated fragments)  
- Validated wall geometry ensuring no missing intersections or endpoints  

**Workflow**  
1. Execute `calibrate_mosaic` to align fragments in a common frame  
2. Run `extract_wall_axes` to identify wall alignment lines  
3. Use `split_intersections` to separate axis crossings  
4. Apply `weld_endpoints` to form continuous wall networks  
5. Trace enclosed rooms with `trace_rooms` for boundary definition  
6. [reuse skill: resolve-door-positions | when: wall network formed | provides: door coordinates]  
   - Inputs: `wall_network` (from step 4)  
   - Generates: `door_positions` for subsequent opening operations  

**Verification**  
Confirm `door_positions` appears in `available_outputs` after execution. Validate that the reused skill produces consistent coordinates across multiple runs.  

**Constraints / Guardrails**  
- Requires explicit wall geometry input (network or solids)  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings  
- The reused `resolve-door-positions` skill must be available in the inventory  

**Output**  
`door_positions` - Coordinates for scheduled door openings in model space
