---
name: dependency-fp12-r16
description: |
  Provisional Skill: Floor Slab Construction Dependency with Door Position Resolution
---

### Provisional Skill: Floor Slab Construction Dependency with Door Position Resolution

**Supported Rule:**  
To fulfill the work order requiring `floor_slabs`, the `build_floor_slabs` tool must be executed **after** establishing room boundaries (`room_boundaries`), wall structures (`wall_solids`), and resolving door positions (`resolve_door_positions`). This step is critical for generating the deliverable, as evidenced by the rejection of the final `publish` action in trajectory R16 when `floor_slabs` were absent.

**Applicability:**  
This rule applies when the starting inventory includes `room_boundaries` (as in R16), wall solids (`wall_solids`), and valid wall geometry for door position resolution. The absence of `floor_slabs` in the final inventory directly correlates with the publication rejection, confirming the necessity of this step.

**Unresolved Cases:**  
- **Alternative Explanation:** Could `floor_slabs` be derived from other outputs (e.g., `metric_mosaic` or `assembled_plan`)? The evidence does not rule this out, as the trajectory did not test this possibility.  
- **Tool Order Ambiguity:** The sequence of `build_floor_slabs` relative to `cut_openings` or `resolve_door_positions` remains untested. The current trajectory assumes wall openings are resolved before floor slabs, but this may not always be required.

**Citation:**  
Trajectory R16's failed publication (`publication_rejected`) confirms that `floor_slabs` were missing, establishing the dependency. The absence of `build_floor_slabs` in the steps validates this rule as a provisional requirement.

[reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions]

## When to Use  
After wall geometry resolution (`resolve_door_positions`) and before floor slab construction (`build_floor_slabs`). Requires `room_boundaries`, `wall_solids`, and validated door positions from prior steps.

## Inputs / Expected Context  
- `room_boundaries` (from `trace_rooms`)  
- `wall_solids` (from `extrude_walls`)  
- `door_positions` (from `resolve_door_positions`)  
- Validated wall geometry ensuring no missing intersections or endpoints  

## Workflow  
1. Confirm `door_positions` exists in `available_outputs` via prior `resolve_door_positions` execution  
2. Execute `build_floor_slabs` tool with current `room_boundaries` and `wall_solids`  
3. Generate `floor_slabs` as output for final deliverables  

## Verification  
Confirm `floor_slabs` appears in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires explicit door position input from `resolve_door_positions`  
- Cannot operate without validated `room_boundaries` or `wall_solids`  
- Must follow `resolve_door_positions` in workflows requiring physical floor slabs  
- Cannot be used for 2D floor planning or unconnected spatial elements  

## Output  
`floor_slabs` - Constructed floor slabs with resolved door positions and room boundaries
