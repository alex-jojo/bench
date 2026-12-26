---
name: dependency-fp12-r11
description: |
  Provisional Skill: Wall Openings Require Extrusion and Door Position Resolution with Reused Atomic Operation
---

### Provisional Skill: Wall Openings Require Extrusion and Door Position Resolution with Reused Atomic Operation

**Supported Rules:**  
1. **Extrude Walls First:** To enable `resolve_door_positions`, wall solids (`wall_solids`) must be generated via `extrude_walls`.  
2. **Ordered Dependency Chain:** `cut_openings` depends on both `wall_solids` and `door_positions`.  
3. **Reuse Requirement:** `resolve_door_positions` must be explicitly called after `extrude_walls` and before `cut_openings`.  

**Unresolved Cases:**  
- **Alternative Path:** `resolve_door_positions` cannot bypass `extrude_walls` due to prerequisite dependencies.  
- **Parallel Steps:** `split_intersections` or `weld_endpoints` may precede `extrude_walls` but are not prerequisites for it.  

**Observations:**  
- Trajectory R11’s failure confirms `resolve_door_positions` requires `wall_solids`.  
- Starting stock lacked `wall_solids`, necessitating `extrude_walls` as a missing step.  

**Applicability:**  
This skill applies to workflows requiring `walls_with_openings` as the deliverable. It mandates checking for `wall_solids` and `door_positions` before `cut_openings`, with `extrude_walls` as a critical prerequisite.  

**Citations:**  
- Trajectory R11 (step 4): `resolve_door_positions` failed due to missing `wall_solids`.  
- Public tools: `extrude_walls` produces `wall_solids`, which is a prerequisite for `cut_openings`.

## Workflow  
1. Execute `extrude_walls` to generate `wall_solids`  
2. [reuse skill: resolve-door-positions | when: wall_solids available | provides: door position coordinates]  
3. Execute `cut_openings` using `wall_solids` and `door_positions`  

## Constraints / Guardrails  
- Requires explicit `wall_solids` input from `extrude_walls`  
- Cannot operate without valid wall geometry (network or solids)  
- Must precede `cut_openings` in workflows requiring physical openings  
- `resolve_door_positions` must be called explicitly before cutting openings  

## Output  
`walls_with_openings` - Wall solids with scheduled door openings executed
