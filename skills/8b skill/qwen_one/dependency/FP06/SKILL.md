

### Reusable Skill: Floor-Plan Processing Workflow

**Supported Rules:**  
1. **Core Sequence for Wall and Door Processing**  
   - Extract wall axes (`extract_wall_axes`) → Split intersections (`split_intersections`) → Weld endpoints (`weld_endpoints`) → Build wall footprints (`build_wall_footprints`) → Extrude walls (`extrude_walls`) → Resolve door positions (`resolve_door_positions`) → Cut openings (`cut_openings`).  
   - *Applicability:* Required for generating `walls_with_openings` (e.g., R05, R11, R18).  

2. **Core Sequence for Room Floors**  
   - Extract wall axes → Split intersections → Weld endpoints → Trace rooms (`trace_rooms`) → Build floor slabs (`build_floor_slabs`).  
   - *Applicability:* Required for generating `floor_slabs` (e.g., R02, R12, R16).  

3. **Core Sequence for Door Position Table**  
   - Extract wall axes → Split intersections → Weld endpoints → Resolve door positions.  
   - *Applicability:* Required for generating `door_positions` (e.g., R01, R06, R13).  

4. **Dependency Checks**  
   - `resolve_door_positions` requires `wall_network` (from `weld_endpoints`).  
   - `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions`.  
   - `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`).  

**Unresolved Cases:**  
- **Alternative Paths:** Some trajectories (e.g., R03, R17) attempt to publish prematurely, bypassing critical steps like `cut_openings` or `build_floor_slabs`. The skill preserves these as counterexamples to ensure dependencies are fully met.  
- **Starting Stock Variability:** Trajectories with pre-existing outputs (e.g., R08, R14) skip earlier steps, but the skill assumes foundational steps (e.g., `extract_wall_axes`, `split_intersections`) are always required unless explicitly confirmed.  

**Key Observations:**  
- All successful trajectories (R01, R02, R05, R10, R11, R12, R14, R16, R18, R20) follow the core sequences above, with variations only in optional steps (e.g., `stitch_sheets`, `calibrate_mosaic`).  
- Failed trajectories (R03, R04, R07, R09, R15, R17, R19) fail due to missing dependencies (e.g., `cut_openings` before `resolve_door_positions`).  

**Recommendation:**  
Use the core sequences as a base, but dynamically adjust based on starting stock and required output. Always validate that `wall_network`, `wall_solids`, and `room_boundaries` are present before final steps like `publish`.