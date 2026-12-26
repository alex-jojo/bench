---
name: dependency-fp02-r02
description: |
  Provisional Skill: **Build Floor Slabs After Room Boundaries are Traced**
---

### Provisional Skill: **Build Floor Slabs After Room Boundaries are Traced**

#### **Supported Rules**
1. **Necessity of `build_floor_slabs`**:  
   The trajectory fails to produce `floor_slabs`, which is the required output for the work order. Since `build_floor_slabs` is the only tool that generates this output, it must be executed after tracing rooms (`trace_rooms`) to fulfill the task.  
   - **Applicability**: This rule applies when `room_boundaries` exist but `floor_slabs` are missing.  
   - **Observation**: Step 7 produces `room_boundaries`, but no subsequent step invokes `build_floor_slabs`. The publication rejection (step 8) confirms `floor_slabs` were absent.  

2. **Order of Operations**:  
   `build_floor_slabs` should follow `trace_rooms` to ensure room boundaries are defined before slab creation.  
   - **Evidence**: The trajectory’s steps logically progress from axes to walls to openings, but `floor_slabs` are never generated.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be derived from other outputs (e.g., `wall_solids` or `metric_mosaic`)?  
  - **Rule Out**: No tool exists to generate `floor_slabs` from these outputs. The only valid producer is `build_floor_slabs`.  
- **Missing Step**: The trajectory skips `build_floor_slabs`, which is critical for the deliverable.  

#### **Untested Possibility**
- **Premature Publication**: The work order attempts to publish before `floor_slabs` are created.  
  - **Evidence**: Step 8’s rejection confirms `floor_slabs` were missing.  

#### **Caveats**
- A single trajectory cannot confirm an "always" rule. Future instances may require `floor_slabs` to be built at different stages (e.g., before tracing rooms).  
- The workflow assumes `trace_rooms` directly precedes `build_floor_slabs`, but dependencies might vary.  

**Trajectory Reference**: `R02` (FP02) highlights the absence of `build_floor_slabs` as the root cause of failure.
