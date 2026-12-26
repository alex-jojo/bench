

# Markdown Skill: Complete Model Assembly and Publication Workflow

## Application Procedure
1. **Calibration**: Use `calibrate_mosaic` to align the plan (required for `trace_rooms`).  
2. **Wall Network Preparation**: Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to form `wall_network`.  
3. **Room Boundaries**: Run `trace_rooms` to generate `room_boundaries` (critical for floor slabs and door positions).  
4. **Floor Slabs**: If target is `floor_slabs`, call `build_floor_slabs` after `trace_rooms`.  
5. **Wall Solids**: Use `extrude_walls` to create `wall_solids` (required for `cut_openings`).  
6. **Door Positions**: Execute `resolve_door_positions` to locate openings (prerequisite for `cut_openings`).  
7. **Cut Openings**: Apply `cut_openings` to produce `walls_with_openings` (mandatory for publication).  
8. **Publication**: Call `publish` only if all required outputs (`walls_with_openings`, `floor_slabs`, `assembled_plan`) are confirmed in inventory.  

---

## Conditional Rules

### **1. Floor Slabs Dependency**
- **Rule**: `build_floor_slabs` must follow `trace_rooms` and `room_boundaries`.  
- **Evidence**: Trajectory R07 failed due to missing `room_boundaries`, and R11 succeeded by completing `trace_rooms → build_floor_slabs`.  
- **Exception**: If `metric_mosaic` is already in starting_stock, calibration steps may be skipped, but this is untested.  

### **2. Door Positions and Openings**
- **Rule**: `resolve_door_positions` must precede `cut_openings` and `trace_rooms`.  
- **Evidence**: R01, R05, R13, and R17 confirm this sequence; skipping it leads to publication rejection.  
- **Exception**: If `door_positions` is pre-existing in inventory, `resolve_door_positions` may be skipped, but this is not validated.  

### **3. Wall Openings Workflow**
- **Rule**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is required for `walls_with_openings`.  
- **Evidence**: R14, R17, and R20 validate this sequence; missing steps cause failure.  
- **Exception**: If `wall_solids` are already present, `extrude_walls` may be skipped, but this is untested.  

### **4. Publication Requirements**
- **Rule**: `publish` is valid **only if** all deliverable outputs (e.g., `walls_with_openings`, `floor_slabs`, `assembled_plan`) are confirmed.  
- **Evidence**: R02, R04, and R18 show publication rejection when required outputs are missing.  
- **Exception**: If deliverable is `complete_model`, ensure `floor_slabs` and `walls_with_openings` are present.  

---

## Unresolved Cases

### **1. Calibration Alternatives**
- **Uncertainty**: Could `calibrate_mosaic` be bypassed if `assembled_plan` already contains metric data?  
- **Evidence**: Trajectory R01 uses `calibrate_mosaic`, but R03 assumes `metric_mosaic` is sufficient.  

### **2. Wall Network Alternatives**
- **Uncertainty**: Is `split_intersections` and `weld_endpoints` strictly required for `trace_rooms`?  
- **Evidence**: R03 and R11 confirm their necessity, but R07’s failure may have other root causes.  

### **3. Parallel Processing**
- **Uncertainty**: Could `resolve_door_positions` and `trace_rooms` be reordered?  
- **Evidence**: R01 and R05 confirm `trace_rooms` must precede `resolve_door_positions`.  

---

## Evidence-Ruled Out

- **Redundant Steps**: No tool other than `cut_openings` produces `walls_with_openings`.  
- **Single-Use Constraints**: Repeating tools (e.g., `cut_openings`) voids the candidate.  
- **Dependency Chains**: `build_floor_slabs` requires `room_boundaries`; skipping `trace_rooms` invalidates it.  

---

## Residual Uncertainty

- **Tool Redundancy**: Could `build_wall_footprints` replace `extrude_walls` in some workflows?  
- **Calibration Scope**: Are `calibrate_east_sheet`/`calibrate_west_sheet` always necessary?  
- **Generalization**: This skill is derived from FP04 trajectories and may not apply to all starting inventories.  

--- 

## Final Notes
This skill is derived from multiple trajectories (R01–R20) and prioritizes sequential dependencies validated by publication outcomes. Adjustments may be needed for different starting inventories or deliverables.