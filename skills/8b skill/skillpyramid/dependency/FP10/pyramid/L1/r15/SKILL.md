---
name: dependency-fp10-r15
description: |
  Skill: **Floor Slab Construction Dependency**
---

### Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To fulfill the work order requiring `floor_slabs`, the `build_floor_slabs` tool must be executed **after** `trace_rooms` and `extrude_and_cut` to ensure room boundaries and wall solids are available as prerequisites.  

**Applicability**:  
- **Required**: `trace_rooms` (to generate `room_boundaries`) and `extrude_and_cut` (to produce `wall_solids`) must complete before `build_floor_slabs`.  
- **Excluded**: The trajectory in **R15** failed because `floor_slabs` was never generated, proving that omitting `build_floor_slabs` invalidates the deliverable.  

**Unresolved Cases**:  
- **Alternative**: Could `floor_slabs` be derived from other tools (e.g., `calibrate_mosaic`)? No, as `metric_mosaic` does not produce floor slabs.  
- **Untested Possibility**: If `wall_network` or `split_axes` were used instead of `build_floor_slabs`, would that suffice? The evidence rules this out, as `floor_slabs` is explicitly required.  

**Citation**: Trajectory **R15** demonstrates that missing `build_floor_slabs` leads to publication rejection, confirming its necessity.

## Purpose
Ensures `build_floor_slabs` is executed after room boundaries and wall solids are available.

## When to Use
After `trace_rooms` and `extrude_and_cut` complete, when `floor_slabs` is required as a deliverable.

## Inputs / Expected Context
- `room_boundaries` (from `trace_rooms`)  
- `extrude_and_cut` (to provide `wall_solids`)  

## Workflow
1. **Reuse Extrusion Sequence**: [reuse skill: extrude_and_cut | when: wall_footprints and door_positions are available | provides: wall_solids]  
2. **Construct Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` from `room_boundaries` and `wall_solids`.  

## Verification
Confirm `wall_solids` is generated via `extrude_and_cut`, and `floor_slabs` appears in `available_outputs` before submission.

## Constraints / Guardrails
- **Mandatory Order**: `extrude_and_cut` must precede `build_floor_slabs`.  
- **Dependency Chain**: `trace_rooms` is required for room boundaries.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `weld_endpoints`.  

## Output
- `floor_slabs` (from `build_floor_slabs`)
