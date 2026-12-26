---
name: dependency-fp11-r17
description: |
  Skill: Wall Openings Require Extrusion and Positioning
---

### Skill: Wall Openings Require Extrusion and Positioning  
**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, walls must first be extruded into solids (`wall_solids`). The trajectory omitted `extrude_walls`, which is a prerequisite for `cut_openings`.  
2. **Door Positioning is Mandatory:** The `resolve_door_positions` tool must be used to determine opening locations. The trajectory skipped this step, leaving no positional data for openings.  
3. **Cutting Requires Valid Inputs:** The `cut_openings` tool depends on both `wall_solids` and `door_positions`. Without these, the output `walls_with_openings` cannot be generated.  

**Applicability:**  
This sequence applies to workflows requiring scheduled openings in walls. The trajectory (R17) failed because it omitted critical steps, proving that `extrude_walls` and `resolve_door_positions` are necessary.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be applied to unextruded walls? The evidence rules this out, as `wall_solids` is a required input.  
- **Tool Order Ambiguity:** Could `resolve_door_positions` be executed earlier? The trajectory’s order suggests it was not needed, but this does not invalidate the necessity of the step.  

**Citation:**  
Trajectory R17’s failure to produce `walls_with_openings` confirms the dependency chain. The absence of `wall_solids` and `door_positions` in the final inventory validates the rules.
