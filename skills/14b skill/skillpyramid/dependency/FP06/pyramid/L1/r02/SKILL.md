---
name: dependency-fp06-r02
description: |
  Provisional Skill: Floor Slab Generation Workflow
---

### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules**  
For tasks requiring `floor_slabs` delivery:  
1. **Wall Network Construction**:  
   - [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall network]  
   - *Observation R02*: This prerequisite enables `wall_footprints` creation (Step 4) and subsequent room boundary identification (Step 5).  

2. **Room Boundary Dependency**:  
   - `trace_rooms` requires `wall_network` and `assembled_plan` (from starting_stock).  
   - *Observation R02*: `room_boundaries` are generated after `wall_network` (Step 5), enabling `build_floor_slabs` (Step 6).  

3. **Submission Triggers**:  
   - `publish` succeeds only when `floor_slabs` and all prerequisite outputs (e.g., `room_boundaries`, `wall_footprints`) are confirmed.  
   - *Observation R02*: Submission (Step 7) occurs after `floor_slabs` are explicitly listed in `available_outputs`.  

**Unresolved Cases**  
- **Untested Alternatives**:  
  - Could `calibrate_east_sheet`/`calibrate_west_sheet` be bypassed if `metric_mosaic` (from starting_stock) already provides sufficient calibration?  
  - *Evidence*: Trajectory R02 did not use these tools, but starting_stock included `metric_mosaic` (produced by `calibrate_mosaic`).  

- **Ruled-Out Possibilities**:  
  - Repeating prior operations (e.g., re-running `extract_wall_axes`) is invalid and voids the candidate.  
  - *Evidence*: Trajectory R02’s steps never reused completed operations, adhering to single-use rules.  

**Applicability**  
This workflow applies to tasks where `assembled_plan` and `metric_mosaic` are preloaded, and `floor_slabs` are the target. Alternative paths (e.g., recalibrating fragments) remain untested but are not contradicted by this evidence.  

**Trajectory Reference**  
- *R02*: Confirmed dependencies: [reuse skill: wall-axis-network-construction] → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` → `publish`.
