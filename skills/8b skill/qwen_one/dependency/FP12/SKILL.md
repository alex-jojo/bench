

### Reusable Skill: Floor-Plan Processing Workflow

**Supported Rules and Applicability:**

1. **Core Sequence for Door Positioning (Target: `door_positions`):**
   - **Prerequisites:** `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`.
   - **Steps:**
     - `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.
   - **Outcome:** Successful in **R01**, **R03**, **R05**, **R07**, **R15**.  
     - **R07** failed due to missing `room_boundaries` (tracing rooms was incomplete).
     - **R01** and **R03** succeeded by ensuring `room_boundaries` via `trace_rooms`.

2. **Core Sequence for Wall Model (Target: `walls_with_openings`):**
   - **Prerequisites:** `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `wall_axes`, `wall_network`.
   - **Steps:**
     - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
   - **Outcome:** Successful in **R05**, **R13**, **R18**, **R19**, **R20**.  
     - **R02** failed due to missing `wall_footprints` (skipped `build_wall_footprints`).
     - **R04** failed due to missing `walls_with_openings` (published prematurely).

3. **Core Sequence for Room Floors (Target: `floor_slabs`):**
   - **Prerequisites:** `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`.
   - **Steps:**
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.
   - **Outcome:** Successful in **R03**, **R09**, **R15**.  
     - **R08** failed due to missing `floor_slabs` (published before `build_floor_slabs`).

4. **General Workflow for `complete_model`:**
   - **Prerequisites:** `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`.
   - **Steps:**
     - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
   - **Outcome:** Successful in **R10**, **R12**, **R19**, **R20**.  
     - **R14** failed due to missing `walls_with_openings` (skipped `cut_openings`).

**Unresolved Cases:**
- **Missing Prerequisites:** Trajectories like **R06** (starting with only `source_sheets`) required additional steps (`stitch_sheets`, `calibrate_mosaic`) before proceeding.
- **Order Sensitivity:** Publishing before completing all required outputs (e.g., **R02**, **R04**, **R08**) led to rejections.
- **Conditional Steps:** Some steps (e.g., `build_floor_slabs`) are only needed for specific targets, while others (e.g., `cut_openings`) are required for `walls_with_openings`.

**Skill Summary:**  
This skill identifies a modular sequence of steps based on the target deliverable, ensuring prerequisite outputs are generated in the correct order. It accounts for variations in starting stock and highlights critical dependencies (e.g., `room_boundaries`, `wall_network`) while avoiding premature publication. Unresolved cases involve missing prerequisites or incorrect step ordering, which require inspection to validate inventory completeness.