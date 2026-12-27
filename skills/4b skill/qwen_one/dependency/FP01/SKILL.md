

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules:**  
1. **Door Positions (door_positions):**  
   - Calibrate east/west sheets → Stitch sheets → Extract wall axes → Split intersections → Weld endpoints → Resolve door positions → Publish.  
   - *Applicable to trajectories R01, R07, R13 (successful when steps are complete).*  

2. **Floor Slabs (floor_slabs):**  
   - Calibrate east/west sheets → Stitch sheets → Extract wall axes → Split intersections → Weld endpoints → Trace rooms → Build floor slabs → Publish.  
   - *Applicable to trajectories R02, R09, R12 (successful when trace_rooms and build_floor_slabs are included).*  

3. **Walls with Openings (walls_with_openings):**  
   - Build wall footprints → Extrude walls → Resolve door positions → Cut openings → Publish.  
   - *Applicable to trajectories R05, R14, R18 (successful when footprints, extrusion, and openings are addressed).*  

4. **Complete Model (complete_model):**  
   - Combine steps from (1) and (2) + Trace rooms → Build floor slabs → Publish.  
   - *Applicable to trajectories R09, R10, R20 (successful when all components are integrated).*  

**Unresolved Cases:**  
- **R03 (Failed):** Missed trace_rooms and build_floor_slabs, leading to incomplete output.  
- **R04 (Failed):** Resolved door positions but skipped trace_rooms, missing critical steps.  
- **R13 (Failed):** Skipped weld_endpoints and trace_rooms, violating sequence dependencies.  

**Key Insight:**  
Publication requires **complete processing chains** tailored to the deliverable. Missing steps (e.g., calibrate sheets, trace rooms) or out-of-order operations (e.g., publishing before resolving doors) result in rejection. Reuse calibrated sheets (east/west) and stitched plans as foundational steps for all deliverables.