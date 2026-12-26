

### Reusable Skill: **Floor-Plan Construction Workflow**

#### **Supported Rules**  
1. **Calibrate & Stitch Sheets**  
   - **Applicability**: Required for all tasks involving `assembled_plan` (e.g., door positions, walls with openings).  
   - **Sequence**: Calibrate east/west sheets → Stitch sheets → Extract wall axes → Split intersections → Weld endpoints.  
   - **Counterexample**: Trajectory R10 failed due to missing `wall_footprints` after welding endpoints.  

2. **Door Position Resolution**  
   - **Applicability**: For `door_positions` (e.g., R01, R05, R12).  
   - **Sequence**: After stitching and welding, resolve door positions.  
   - **Unresolved Case**: R03 failed to publish despite resolving door positions, possibly due to missing wall solids.  

3. **Room Tracing & Floor Slabs**  
   - **Applicability**: For `floor_slabs` (e.g., R02, R11, R20).  
   - **Sequence**: Trace rooms → Build floor slabs.  
   - **Counterexample**: R04 failed to trace rooms, skipping this step.  

4. **Wall Construction with Openings**  
   - **Applicability**: For `walls_with_openings` (e.g., R05, R14, R18).  
   - **Sequence**: Build wall footprints → Extrude walls → Resolve door positions → Cut openings.  
   - **Unresolved Case**: R03 failed to extrude walls, bypassing openings.  

5. **Publication Check**  
   - **Applicability**: Only publish when all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are present.  
   - **Counterexample**: R06 rejected due to missing `floor_slabs` before publication.  

#### **Unresolved Alternatives**  
- **Order of Wall Processing**: Some trajectories (e.g., R05, R14) build footprints before extruding, while others (R03) skip steps.  
- **Prerequisites for `complete_model`**: Requires both `floor_slabs` and `walls_with_openings`, but R03 failed to validate this.  

#### **Key Observations**  
- **Common Prerequisites**: `assembled_plan`, `wall_network`, and `door_positions` are foundational for most tasks.  
- **Failure Patterns**: Missing steps (e.g., tracing rooms, extruding walls) or incomplete inventory (e.g., `floor_slabs`) lead to rejections.  
- **Optimal Path**: Prioritize calibrating, stitching, and axis processing early to enable downstream steps.  

This skill balances required steps with flexibility, ensuring minimal calls while avoiding invalid sequences.