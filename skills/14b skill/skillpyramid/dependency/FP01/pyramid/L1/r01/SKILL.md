---
name: dependency-fp01-r01
description: |
  Door Position Calibration Workflow with Reused Plan Preparation
---

### Door Position Calibration Workflow

**Supported Rules & Applicability**  
- **Required Sequence**: Reuse `plan-preparation-workflow` to obtain `wall_network` and `assembled_plan`, then resolve door positions via `resolve_door_positions`.  
- **Dependency Chain**:  
  `door_positions` → `wall_network` (via `plan-preparation-workflow`) → `split_axes` (via plan preparation) → `wall_axes` (via plan preparation) → `assembled_plan` (via plan preparation) → `west_metric`/`east_metric` (via calibration).  
- **Starting Stock**: If `east_metric` is already present (as in this case), only calibrate missing fragments (e.g., `west_metric`).  

**Observations from Trajectory R01**  
- Successfully produced `door_positions` by reusing `plan-preparation-workflow` (which handles calibration, stitching, axis processing, and welding), then resolving door positions.  
- Confirmed that `resolve_door_positions` depends on a complete `wall_network` from the reused workflow.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `calibrate_east_sheet` is required if `east_metric` is not in starting stock (assumed here to be pre-provided).  
- **Ruled Out**: Irrelevance of `build_floor_slabs` or `extrude_walls` for this deliverable; no evidence of dependency on `room_boundaries` or `floor_slabs`.  

**Alternative Explanations**  
- If `east_metric` were missing, `calibrate_east_sheet` would also be required.  
- The order of `split_intersections` and `weld_endpoints` could theoretically be reordered, but the trajectory confirms the tested sequence as valid.

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Resolve door positions using `resolve_door_positions` on the prepared wall network

## Verification
Confirm presence of:
- `door_positions` (final output)
- `wall_network` (from plan-preparation-workflow)
- `assembled_plan` (from plan-preparation-workflow)

## Constraints / Guardrails
- Must be executed after `plan-preparation-workflow` completes successfully
- Cannot be reused if starting_stock already contains all required outputs from plan preparation
- Fails if plan preparation workflow produces invalid metrics or incomplete wall network

## Output
Door positions (`door_positions`) derived from calibrated and assembled plan
