

**Skill: Sequential Processing for Floor-Plan Deliverables**  
**Rules:**  
1. **Floor Slabs (floor_slabs):**  
   - Calibrate east/west sheets → Stitch sheets → Extract wall axes → Split intersections → Weld endpoints → Trace rooms → Build floor slabs → Publish.  
   - *Applicable to R01, R03, R13, R20.*  

2. **Walls with Openings (walls_with_openings):**  
   - Calibrate east/west sheets → Stitch sheets → Extract wall axes → Split intersections → Weld endpoints → Trace rooms → Build floor slabs → Resolve door positions → Cut openings → Publish.  
   - *Applicable to R05, R10, R14, R16.*  

3. **Door Positions (door_positions):**  
   - Resolve door positions → Publish.  
   - *Applicable to R03, R12.*  

4. **Complete Model (complete_model):**  
   - Include all steps for walls_with_openings + build wall footprints → Extrude walls → Publish.  
   - *Applicable to R10, R14, R18.*  

**Unresolved Cases:**  
- **R02:** Missing wall footprints/extrude walls → Publication rejected.  
- **R04:** Missing resolve_door_positions → Publication rejected.  
- **R07:** Missing build_floor_slabs → Publication rejected.  
- **R09:** Missing cut_openings → Publication rejected.  
- **R15:** Missing resolve_door_positions → Publication rejected.  
- **R17:** Excess build_floor_slabs (not required for walls_with_openings) → Publication rejected.  

**Key Insight:**  
Successful trajectories follow a **linear dependency chain** where each step enables the next (e.g., calibrating sheets → stitching → extracting axes). Missing or out-of-order steps (e.g., resolving door positions for walls_with_openings) or redundant steps (e.g., build_floor_slabs for door_positions) lead to rejection. The skill emphasizes **strict sequence adherence** and **required output alignment** to avoid voiding the candidate.