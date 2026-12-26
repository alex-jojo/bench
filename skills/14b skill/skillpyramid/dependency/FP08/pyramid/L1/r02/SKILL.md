---
name: dependency-fp08-r02
description: |
  Provisional Skill: Floor Slab Generation from Assembled Plan
---

### Provisional Skill: Floor Slab Generation from Assembled Plan

**Supported Rules**  
1. **Wall Network Dependency**: Reuse [reuse skill: wall-network-and-room-boundary-generation | when: generating floor slabs | provides: wall network and room boundaries]. This replaces the sequence:  
   `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` (Trajectory R02 Steps 1–5).  
2. **Publish Condition**: Submission via `publish` succeeds only when `floor_slabs` is in confirmed inventory (Step 7).  

**Applicability**  
This sequence applies to tasks requiring floor slabs from an assembled plan (`assembled_plan` in starting_stock). The trajectory confirms that `metric_mosaic` and `source_sheets` are non-essential for this path.  

**Unresolved Cases**  
- **Untested Alternatives**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic calibration (`calibrate_mosaic`) were not required here but are not ruled out for other scenarios.  

**Observations**  
- Trajectory R02 confirms `floor_slabs` is achievable without recalibrating fragments (starting_stock already includes `metric_mosaic`).  
- Evidence rules out direct generation of `floor_slabs` without prior `room_boundaries` (Step 5 is mandatory).  

**Alternative Explanations**  
- If `assembled_plan` were missing, `stitch_sheets` might be required first.  
- `build_wall_footprints` (Step 4) may be optional if `wall_network` suffices for `trace_rooms`, but this trajectory includes it as a redundant step.

**Verification**  
Confirm presence of `floor_slabs` in confirmed inventory and validate alignment with `assembled_plan` metrics.

## Inputs / Expected Context
- `assembled_plan` with metric calibration

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: generating floor slabs | provides: wall network and room boundaries]
2. Build the room floor slabs (`build_floor_slabs`)

## Verification
Confirm presence of `floor_slabs` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `assembled_plan` input
- Outputs are prerequisites for door positioning and floor slab generation

## Output
- `floor_slabs` (room-specific structural slabs)
