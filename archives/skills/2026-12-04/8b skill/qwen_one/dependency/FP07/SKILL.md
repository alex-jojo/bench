

### Reusable Skill: Floor-Plan Processing Workflow for Targeted Outputs

**Supported Rules:**  
1. **Core Sequence for Structural Preparation:**  
   - **Calibrate & Stitch Sheets:** Use `stitch_sheets` to align fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) into an `assembled_plan`.  
   - **Extract & Split Axes:** Use `extract_wall_axes` and `split_intersections` to generate `wall_axes` and `split_axes`.  
   - **Weld Endpoints:** Use `weld_endpoints` to form a `wall_network`.  
   - **Build Wall Footprints:** Use `build_wall_footprints` to create `wall_footprints`.  
   - **Trace Rooms:** Use `trace_rooms` to identify `room_boundaries`.  

2. **Target-Specific Final Steps:**  
   - **Floor Slabs (`floor_slabs`):** Follow core steps, then use `build_floor_slabs`.  
   - **Door Positions (`door_positions`):** Follow core steps, then use `resolve_door_positions`.  
   - **Walls with Openings (`walls_with_openings`):** After core steps, use `extrude_walls` → `resolve_door_positions` → `cut_openings`.  

**Applicability:**  
- **Success Cases (R01, R03, R06, R10, R12, R13, R16, R18, R20):** Follow the core sequence with target-specific final steps.  
- **Failure Cases (R02, R04, R07, R08, R09, R11, R14, R15, R17, R19):** Often missing critical steps (e.g., `extrude_walls` before `cut_openings`, or incomplete `trace_rooms`).  

**Unresolved Cases:**  
- **Ambiguity in Order:** Some workflows (e.g., R02, R04) fail due to missing steps (e.g., `extrude_walls`) or incorrect sequencing.  
- **Dependency on Intermediate Outputs:** `resolve_door_positions` requires `room_boundaries` and `wall_network`, which must be validated before use.  
- **Partial Overlaps:** Trajectories like R03 and R06 share core steps but diverge in final actions, highlighting the need to adapt the workflow based on the target output.  

**Skill Summary:**  
This skill outlines a standardized sequence for preparing floor plans, with conditional final steps based on the required output. It emphasizes the necessity of intermediate outputs (e.g., `wall_network`, `room_boundaries`) and identifies common failure points (e.g., missing `extrude_walls`). Unresolved cases require further validation of step dependencies or additional tools.