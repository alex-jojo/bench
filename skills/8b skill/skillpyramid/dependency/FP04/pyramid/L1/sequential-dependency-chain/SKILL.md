---
name: sequential-dependency-chain
description: |
  High-level workflow for linear task execution with prerequisite dependencies
---

### Sequential Dependency Chain Workflow

**Purpose**  
Orchestrate linear task execution where each step's output is a prerequisite for the next, ensuring structured progression from calibration to final publication.

**When to Use**  
When tasks require sequential processing of calibration, wall network creation, room tracing, structural modifications, and final deliverable publication. Valid for workflows involving `assembled_plan`, `metric_mosaic`, and `source_sheets` as foundational inputs.

**Inputs / Expected Context**  
- Starting inventory must include `assembled_plan`, `metric_mosaic`, and `source_sheets` for calibration.  
- Intermediate outputs like `wall_network`, `room_boundaries`, and `wall_solids` must be generated in sequence.  
- Final deliverables like `floor_slabs`, `walls_with_openings`, or `complete_model` require explicit construction steps.

**Workflow**  
1. **Calibration/Alignment**  
   - Execute `calibrate_mosaic` (or `calibrate_east_sheet`, `calibrate_west_sheet`) to align fragments into `metric_mosaic`.  
   - Use `stitch_sheets` to register fragments if `assembled_plan` lacks metric data.  

2. **Wall Network Creation**  
   - Perform `split_intersections` → `weld_endpoints` → `extract_wall_axes` to form `wall_network`.  
   - Optional: Use `build_wall_footprints` as an alternative prerequisite for `extrude_walls`.  

3. **Room Tracing**  
   - Run `trace_rooms` to generate `room_boundaries` using `wall_network` and `assembled_plan`.  

4. **Structural Modifications**  
   - **Floor Slabs**: Execute `build_floor_slabs` after `trace_rooms` to produce `floor_slabs`.  
   - **Wall Openings**:  
     - Extrude walls via `extrude_walls` → resolve door positions with `resolve_door_positions` → cut openings via `cut_openings` to generate `walls_with_openings`.  
   - Ensure `door_positions` is explicitly resolved before `cut_openings` (mandatory for publication).  

5. **Final Publication**  
   - Validate all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are in inventory.  
   - Use `publish` only after completing all structural and calibration steps.  

**Verification**  
- Confirm incremental progress via `process_score` increments.  
- Ensure each step's output is present before advancing to the next.  
- Validate publication success with `publication_accepted` or reject with `publication_rejected` based on missing artifacts.  

**Constraints / Guardrails**  
- **Order Dependency**: Steps must follow calibration → wall network → room tracing → structural modifications → publication.  
- **Single-Use Tools**: Repeating steps (e.g., `cut_openings` after `walls_with_openings`) voids the workflow.  
- **Mandatory Steps**: `resolve_door_positions` is required for `walls_with_openings` and publication; `build_floor_slabs` is critical for `complete_model`.  
- **No Shortcuts**: `trace_rooms` and `resolve_door_positions` cannot be skipped for `walls_with_openings`.  

**Output**  
A validated sequence of operations producing structured deliverables (`floor_slabs`, `walls_with_openings`, `complete_model`) with guaranteed prerequisite fulfillment.
