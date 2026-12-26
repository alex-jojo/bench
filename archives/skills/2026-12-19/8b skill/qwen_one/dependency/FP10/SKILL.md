

### Reusable Skill: Floor-Plan Construction Workflow

**Supported Rules:**
1. **Preprocessing Sequence**:  
   - **Split Intersections** and **Weld Endpoints** to create a coherent wall network (`split_intersections` → `weld_endpoints`).  
   - **Trace Rooms** to identify room boundaries (`trace_rooms`).  
   - **Resolve Door Positions** to locate openings in model coordinates (`resolve_door_positions`).  

2. **Component-Specific Steps**:  
   - **Build Floor Slabs** after tracing rooms (`build_floor_slabs`).  
   - **Build Wall Footprints** and **Extrude Walls** to create wall solids (`build_wall_footprints` → `extrude_walls`).  
   - **Cut Openings** after resolving door positions to finalize walls with openings (`cut_openings`).  

3. **Publication Condition**:  
   - **Publish** only when all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are present in the inventory.  

**Applicability**:  
- **Door Position Table (R01, R07, R13)**: Requires `resolve_door_positions` directly.  
- **Room Floors (R03, R11)**: Requires `trace_rooms` → `build_floor_slabs`.  
- **Wall Model (R05, R12)**: Requires `build_wall_footprints` → `extrude_walls` → `cut_openings`.  
- **Complete Model (R10, R14, R19)**: Combines all steps: preprocessing → component building → openings → publication.  

**Unresolved Cases**:  
- **Missing Starting Stock**: Trajectories like R08 failed due to missing `wall_footprints` (e.g., `stitch_sheets` was used but not sufficient).  
- **Order Dependency**: R02 failed because `cut_openings` was applied before resolving door positions.  
- **Alternative Paths**: Some workflows (e.g., R05) bypass `resolve_door_positions` if openings are already defined.  

**Example Rule Chain**:  
1. `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  

**Citations**:  
- **R01**: Door positions via `resolve_door_positions` alone.  
- **R05**: Walls_with_openings via `cut_openings` after extrusion.  
- **R10**: Complete model via full preprocessing + component building.  

This skill balances common preprocessing steps with target-specific actions, ensuring adaptability across different deliverables. Unresolved cases highlight the need for dynamic adjustments based on starting stock and task requirements.