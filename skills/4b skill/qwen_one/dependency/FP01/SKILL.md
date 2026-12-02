

### Skill: Sequential Calibration and Assembly for Floor-Plan Outputs  
**Supported Rules**:  
1. **Calibrate Sheets**: Calibrate east and west fragments if not already present.  
2. **Stitch Sheets**: Combine fragments into an assembled plan.  
3. **Extract Axes**: Extract wall axes from the plan.  
4. **Split Intersections**: Split axes at crossings/junctions.  
5. **Weld Endpoints**: Join coincident endpoints into a wall network.  
6. **Resolve Doors**: Locate scheduled openings in model coordinates.  
7. **Conditional Steps**:  
   - **Door Positions**: Publish after resolving doors.  
   - **Floor Slabs**: Trace rooms and build slabs after resolving doors.  
   - **Walls with Openings**: Cut openings after resolving doors.  

**Applicability**:  
- Apply the core sequence (calibrate, stitch, extract, split, weld, resolve doors) for all tasks.  
- Add **trace_rooms** and **build_floor_slabs** if the target is **floor_slabs**.  
- Add **cut_openings** if the target is **walls_with_openings**.  

**Unresolved Cases**:  
- **Tracing Rooms**: Required for floor_slabs but optional for other outputs (e.g., R01 skips it).  
- **Wall Footprints/Extrusion**: Used in some workflows (e.g., R05, R14) but not others (e.g., R01).  

**Trajectory Evidence**:  
- **R01** (door_positions): Calibrate → stitch → extract → split → weld → resolve → publish.  
- **R02** (floor_slabs): Calibrate → stitch → extract → split → weld → trace → build → publish.  
- **R05** (walls_with_openings): Calibrate → stitch → extract → split → weld → resolve → cut → publish.  
- **R09** (complete_model): Calibrate → stitch → extract → split → weld → trace → build → cut → publish.  

**Key Insight**: The core sequence is universal, but **conditional steps** (trace, build, cut) are tailored to the required output. Unresolved alternatives (e.g., tracing vs. skipping) are preserved for flexibility.