

**Skill: Sequential Component Construction for Floor-Plan Tasks**  
**Rules:**  
1. **Calibrate Mosaic**: If `metric_mosaic` is not in starting stock, first calibrate the mosaic (`calibrate_mosaic`).  
2. **Wall Network Prep**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to create a unified wall network.  
3. **Room Boundaries**: Trace rooms (`trace_rooms`) if required for floor slabs (`floor_slabs`) or room-specific outputs.  
4. **Floor/ Wall Construction**:  
   - Build floor slabs (`build_floor_slabs`) if target is `floor_slabs`.  
   - Build wall footprints (`build_wall_footprints`) and extrude walls (`extrude_walls`) if target involves full-height walls.  
5. **Door Handling**: Resolve door positions (`resolve_door_positions`) if target is `door_positions` or requires door placement.  
6. **Openings**: Cut openings (`cut_openings`) if target is `walls_with_openings` or `complete_model`.  
7. **Publish**: Only submit (`publish`) when all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are in available_outputs.  

**Applicability**:  
- **Success Cases**: R01, R03, R05, R10, R11, R12, R14, R18, R19, R20 followed this sequence, ensuring prerequisite steps (e.g., wall network prep, room tracing) were completed before final outputs.  
- **Failure Cases**: R02, R06, R08, R09, R13, R15, R16, R17 failed due to missing steps (e.g., uncompleted wall network prep before resolving doors or cutting openings).  

**Unresolved Alternatives**:  
- **Calibrate Mosaic**: Required in R01 but optional in R03/R10.  
- **Room Tracing**: Not always needed (e.g., R05 skips `trace_rooms` for `walls_with_openings`).  
- **Openings**: `cut_openings` is conditional on prior wall extrusion.  

**Counterexamples**:  
- **R08**: Failed to build wall footprints due to missing `split_intersections`/`weld_endpoints` steps.  
- **R06**: Published without `floor_slabs`, violating the rule to only submit when all required outputs are present.  

**Key Insight**:  
The skill ensures **prerequisite steps are completed in order** (e.g., wall network prep before door resolution) and **only publishes when all required outputs are available**, avoiding redundant or missing operations.