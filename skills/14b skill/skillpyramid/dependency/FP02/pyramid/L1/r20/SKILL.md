---
name: dependency-fp02-r20
description: |
  Provisional Skill: Floor-Plan Model Completion with Reused Wall-Opening Sequence
---

### Provisional Skill: Floor-Plan Model Completion with Reused Wall-Opening Sequence

**Established Rules from Observations (Trajectory R20):**  
1. **Sequence Dependency**:  
   - `build_floor_slabs` must precede `build_wall_footprints` and the wall-opening sequence to ensure foundational elements are in place before wall construction.  
   - The wall-opening sequence (`extrude-walls-cut-openings-sequence`) must be called after `build_wall_footprints` to ensure wall_network is available.  

2. **Required Artifacts for Submission**:  
   - The deliverable `complete_model` requires:  
     - `floor_slabs` (produced by `build_floor_slabs`).  
     - `walls_with_openings` (produced by `extrude-walls-cut-openings-sequence`).  
   - All intermediate outputs (e.g., `wall_solids`, `door_positions`) must be confirmed in inventory before calling `publish`.  

3. **Irreversible Processing**:  
   - Repeating any step (e.g., re-running `build_floor_slabs`) voids the candidate.  
   - Steps like `extrude-walls-cut-openings-sequence` consume work units and cannot be skipped.  

**Untested Possibilities**:  
- Could `resolve_door_positions` be deferred until after `extrude_walls`? (Not ruled out, but trajectory R20 resolved positions before extrusion.)  
- Might `stitch_sheets` or `calibrate_mosaic` be required for `assembled_plan`? (Starting stock included `assembled_plan`, so untested.)  

**Evidence-Ruled-Out Cases**:  
- Repeating `build_wall_footprints` after `extrude-walls-cut-openings-sequence` would void the candidate (per trajectory R20’s irreversible failure rule).  
- Submitting before `walls_with_openings` is confirmed would fail (trajectory R20 only called `publish` after all required outputs were present).  

**Alternative Explanations Preserved**:  
- The order of `split_intersections` and `weld_endpoints` might vary if `wall_network` were not pre-existing in starting stock.  
- `calibrate_east_sheet`/`calibrate_west_sheet` may be optional if `metric_mosaic` is already validated.  

This skill applies to instance `FP02` and similar floor-plan tasks requiring slab/wall construction with openings. Further testing is needed to confirm generalizability.

## Workflow
1. [reuse skill: build_floor_slabs | when: initial state | provides: floor_slabs]
2. [reuse skill: build_wall_footprints | when: floor_slabs available | provides: wall_network]
3. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network available | provides: walls_with_openings]

## Verification
Confirm `walls_with_openings` is in the inventory after executing the wall-opening sequence.

## Constraints / Guardrails
- Must execute `build_floor_slabs` before `build_wall_footprints` and the wall-opening sequence
- Cannot reuse `wall_solids` from prior processing (single-use constraint)
- Requires sufficient work units to complete the wall-opening sequence
- Cannot be applied if `wall_network` is missing
- The wall-opening sequence must be called in its entirety as an atomic operation

## Inputs / Expected Context
- wall_network (from weld_endpoints or similar operations)
