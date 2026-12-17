

### Skill: **Core Floor-Plan Processing Sequence**

#### **Supported Rules**  
1. **Calibration and Assembly**  
   - **Rule**: If `east_metric` or `west_metric` are missing, calibrate the respective sheet first.  
   - **Applicability**: Required for all tasks involving `assembled_plan`.  
   - **Evidence**: Trajectories R01, R02, R05, R09, R14, R18 all begin with calibrating sheets (east/west) before stitching.  

2. **Sheet Stitching**  
   - **Rule**: Use `stitch_sheets` to create `assembled_plan` from calibrated fragments.  
   - **Applicability**: Mandatory for tasks requiring wall/room analysis.  
   - **Evidence**: All successful trajectories (e.g., R01, R02, R05) include `stitch_sheets` as a critical early step.  

3. **Wall Axis Extraction**  
   - **Rule**: Extract wall axes via `extract_wall_axes` to define structural boundaries.  
   - **Applicability**: Required for subsequent wall processing (e.g., openings, floor slabs).  
   - **Evidence**: Trajectories R01, R02, R05, R09, R14, R18 all use `extract_wall_axes` post-stitching.  

4. **Intersection Splitting and Endpoint Welding**  
   - **Rule**: Split axes at intersections (`split_intersections`) and weld endpoints (`weld_endpoints`) to form a coherent wall network.  
   - **Applicability**: Necessary for resolving door positions and room boundaries.  
   - **Evidence**: All successful workflows (e.g., R01, R02, R05) include these steps to create `wall_network`.  

5. **Door Position Resolution**  
   - **Rule**: Use `resolve_door_positions` to map openings to model coordinates.  
   - **Applicability**: Mandatory for tasks requiring door data (e.g., `door_positions`).  
   - **Evidence**: Trajectories R01, R05, R09, R14, R18 all resolve door positions before finalizing outputs.  

#### **Target-Specific Branching**  
- **For `floor_slabs`**:  
  - **Rule**: Trace rooms (`trace_rooms`) and build floor slabs (`build_floor_slabs`).  
  - **Evidence**: Trajectories R02, R12, R20 follow this path.  

- **For `walls_with_openings`**:  
  - **Rule**: Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), and cut openings (`cut_openings`).  
  - **Evidence**: Trajectories R05, R09, R14, R18 use this sequence.  

- **For `complete_model`**:  
  - **Rule**: Combine floor slabs, walls, and door openings.  
  - **Evidence**: Trajectories R03, R09, R10, R18 achieve this via integrated steps.  

#### **Unresolved Cases**  
- **Missing Dependencies**: Some trajectories (e.g., R03, R04) fail due to missing intermediate steps (e.g., `build_wall_footprints`).  
- **Order of Operations**: Conflicts arise when steps like `build_floor_slabs` are attempted before `trace_rooms` (e.g., R04).  

#### **Key Insight**  
The core sequence (`calibrate → stitch → extract axes → split/weld → resolve doors`) is universal, but downstream steps depend on the required output. This skill ensures minimal calls by reusing precomputed artifacts and prioritizing critical processing steps.